# /// script
# requires-python = ">=3.10"
# dependencies = ["pikepdf>=9", "pillow>=10"]
# ///
"""Genera los PDF de imprenta de los plafones: CMYK, FOGRA51, PDF/X-4.

Uso (desde esta carpeta):

    uv run genera-pdf-imprenta.py

Pasos por cada SVG:

1. Inkscape exporta el SVG a PDF vectorial (RGB), con los textos en trazados.
2. Cada color se convierte de sRGB a CMYK con el perfil PSO Coated v3
   (FOGRA51), propósito relativo colorimétrico con compensación de punto negro.
3. Se añaden el perfil de salida y los metadatos que exige PDF/X-4.

El perfil ICC se descarga de eci.org la primera vez y se guarda junto a este
script (está en .gitignore).

Solo sirve para diseños vectoriales de colores planos y degradados lineales:
si un SVG lleva imágenes, patrones o tipografías incrustadas, el script se
detiene en vez de dejar algo en RGB sin avisar.
"""

from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

import pikepdf
from pikepdf import Array, Dictionary, Name, Operator
from PIL import Image, ImageCms

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "imprenta"
INKSCAPE = "/Applications/Inkscape.app/Contents/MacOS/inkscape"
ICC = AQUI / "PSOcoated_v3.icc"
ICC_URL = "https://www.eci.org/lib/exe/pso-coated_v3.zip"

PLAFONES = {
    "base-70x50-tdv1": "Plafó base TDV 1, 700 × 500 mm",
    "base-70x50-tdv2": "Plafó base TDV 2, 700 × 500 mm",
    "vertical-70x50-tdv1": "Plafó vertical TDV 1, 700 × 500 mm",
    "vertical-70x50-tdv2": "Plafó vertical TDV 2, 700 × 500 mm",
}

# Tramos en que se parte cada degradado: se interpola en RGB, como en pantalla,
# y se convierte cada parada, para que el degradado no cambie de recorrido.
TRAMOS_DEGRADADO = 16


def perfil_icc() -> Path:
    if not ICC.exists():
        print(f"Descargando el perfil FOGRA51 de {ICC_URL}")
        peticion = urllib.request.Request(ICC_URL, headers={"User-Agent": "curl"})
        with urllib.request.urlopen(peticion) as respuesta:
            datos = respuesta.read()
        with zipfile.ZipFile(io.BytesIO(datos)) as z:
            nombre = next(n for n in z.namelist() if n.endswith("PSOcoated_v3.icc"))
            ICC.write_bytes(z.read(nombre))
    return ICC


class Conversor:
    """Convierte colores sRGB (0-1) a CMYK (0-1) con el perfil de salida."""

    def __init__(self, icc: Path):
        self.transformacion = ImageCms.buildTransform(
            ImageCms.createProfile("sRGB"),
            ImageCms.getOpenProfile(str(icc)),
            "RGB",
            "CMYK",
            renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
            flags=ImageCms.Flags.BLACKPOINTCOMPENSATION,
        )
        self.usados: dict[tuple[int, int, int], tuple[float, ...]] = {}

    def cmyk(self, rgb, redondear=True) -> list[Decimal]:
        rgb8 = tuple(round(float(v) * 255) for v in rgb)
        pixel = Image.new("RGB", (1, 1), rgb8)
        c, m, y, k = ImageCms.applyTransform(pixel, self.transformacion).getpixel((0, 0))
        valores = [v / 255 for v in (c, m, y, k)]
        if redondear:  # porcentajes enteros de tinta en los colores planos
            valores = [round(v, 2) for v in valores]
            self.usados[rgb8] = tuple(valores)
        return [Decimal(f"{v:.4f}").normalize() + Decimal(0) for v in valores]


def convertir_contenido(pdf: pikepdf.Pdf, objeto, conv: Conversor) -> None:
    nuevas = []
    for operandos, operador in pikepdf.parse_content_stream(objeto):
        operandos = list(operandos)
        op = str(operador)
        if op in ("rg", "RG"):
            operandos = conv.cmyk(operandos)
            operador = Operator("k" if op == "rg" else "K")
        elif op in ("g", "G"):
            gris = float(operandos[0])
            operandos = conv.cmyk((gris, gris, gris))
            operador = Operator("k" if op == "g" else "K")
        elif op in ("cs", "CS", "sc", "SC", "scn", "SCN", "BI", "Tf"):
            raise SystemExit(f"Operador «{op}» no previsto: revisa el SVG.")
        nuevas.append((operandos, operador))
    objeto.write(pikepdf.unparse_content_stream(nuevas))


def convertir_degradado(pdf: pikepdf.Pdf, sombreado, conv: Conversor) -> None:
    funcion = sombreado.Function
    if sombreado.ColorSpace != Name.DeviceRGB or funcion.FunctionType != 2 or funcion.N != 1:
        raise SystemExit("Degradado no previsto: revisa el SVG.")
    c0 = [float(v) for v in funcion.C0]
    c1 = [float(v) for v in funcion.C1]
    n = TRAMOS_DEGRADADO
    paradas = []
    for i in range(n + 1):
        t = i / n
        rgb = [a + (b - a) * t for a, b in zip(c0, c1)]
        paradas.append(conv.cmyk(rgb, redondear=i in (0, n)))
    sombreado.ColorSpace = Name.DeviceCMYK
    sombreado.Function = Dictionary(
        FunctionType=3,
        Domain=[0, 1],
        Functions=Array(
            Dictionary(FunctionType=2, Domain=[0, 1], N=1, C0=paradas[i], C1=paradas[i + 1])
            for i in range(n)
        ),
        Bounds=[Decimal(i) / n for i in range(1, n)],
        Encode=[0, 1] * n,
    )


def a_pdfx4(origen: Path, destino: Path, titulo: str, icc: Path, conv: Conversor) -> None:
    with pikepdf.open(origen) as pdf:
        pagina = pdf.pages[0]
        pagina.contents_coalesce()
        convertir_contenido(pdf, pagina.obj.Contents, conv)

        for objeto in pdf.objects:
            if not isinstance(objeto, (pikepdf.Dictionary, pikepdf.Stream)):
                continue
            if objeto.get("/Subtype") == Name.Image or "/PatternType" in objeto:
                raise SystemExit("Imagen o patrón no previsto: revisa el SVG.")
            if objeto.get("/Type") == Name.Font:
                raise SystemExit("Tipografía sin convertir a trazados.")
            if objeto.get("/SMask") not in (None, Name("/None")):
                raise SystemExit("Máscara de transparencia no prevista: revisa el SVG.")
            if objeto.get("/Subtype") == Name.Form:
                convertir_contenido(pdf, objeto, conv)
            if "/ShadingType" in objeto:
                convertir_degradado(pdf, objeto, conv)
            grupo = objeto.get("/Group")
            if grupo is not None and grupo.get("/CS") == Name.DeviceRGB:
                grupo.CS = Name.DeviceCMYK

        # La página mide exactamente el tamaño final: sin sangre ni marcas.
        pagina.obj.TrimBox = pagina.obj.MediaBox
        if "/StructParents" in pagina.obj:
            del pagina.obj["/StructParents"]

        perfil = pdf.make_stream(icc.read_bytes(), N=4)
        pdf.Root.OutputIntents = Array([
            pdf.make_indirect(Dictionary(
                Type=Name.OutputIntent,
                S=Name.GTS_PDFX,
                OutputConditionIdentifier="FOGRA51",
                OutputCondition="PSO Coated v3 (FOGRA51)",
                RegistryName="http://www.color.org",
                Info="PSO Coated v3 (ECI)",
                DestOutputProfile=perfil,
            ))
        ])

        ahora = datetime.now(timezone.utc).astimezone().replace(microsecond=0)
        pdf.docinfo.Title = titulo
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta.load_from_docinfo(pdf.docinfo)
            meta["dc:title"] = titulo
            meta["xmp:CreateDate"] = meta.get("xmp:CreateDate") or ahora.isoformat()
            meta["xmp:ModifyDate"] = ahora.isoformat()
            meta["xmp:MetadataDate"] = ahora.isoformat()
            meta["pdf:Trapped"] = "False"
            meta["{http://www.npes.org/pdfx/ns/id/}GTS_PDFXVersion"] = "PDF/X-4"
        pdf.docinfo.Trapped = Name("/False")
        pdf.docinfo.ModDate = ahora.strftime("D:%Y%m%d%H%M%S") + ahora.strftime("%z")[:3] + "'" + ahora.strftime("%z")[3:] + "'"

        pdf.save(destino, min_version="1.6", linearize=False)


def main() -> None:
    icc = perfil_icc()
    conv = Conversor(icc)
    SALIDA.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, titulo in PLAFONES.items():
            rgb = Path(tmp) / f"{nombre}.pdf"
            subprocess.run(
                [INKSCAPE, str(AQUI / f"{nombre}.svg"), "--export-type=pdf",
                 "--export-text-to-path", f"--export-filename={rgb}"],
                check=True, stderr=subprocess.DEVNULL,
            )
            a_pdfx4(rgb, SALIDA / f"{nombre}.pdf", titulo, icc, conv)
            print(f"imprenta/{nombre}.pdf")

    print("\nColores planos (sRGB → CMYK %, tinta total):")
    for rgb8, valores in sorted(conv.usados.items()):
        c, m, y, k = (round(v * 100) for v in valores)
        print(f"  #{rgb8[0]:02X}{rgb8[1]:02X}{rgb8[2]:02X} → C{c} M{m} Y{y} K{k}  ({c + m + y + k} %)")


if __name__ == "__main__":
    sys.exit(main())
