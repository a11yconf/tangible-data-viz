# Plafones

Diseño de los cuatro plafones de foam de Zaragoza 2026 y material para la imprenta. Todos miden 70 cm de ancho × 50 cm de alto.

El montaje y el diseño están explicados en el [readme de la edición](../readme.md#montaje).

## Para la imprenta

- [Instrucciones para la imprenta](imprenta/instruccions-impremta.md): el texto que se envía a la imprenta, en catalán. Explica los archivos, la impresión y el corte, el límite de medidas para el transporte y el soporte de los plafones verticales.
- PDF listos para imprimir, a tamaño real, en CMYK (FOGRA51, PDF/X-4) y con los textos convertidos a trazados:
  - [`base-70x50-tdv1.pdf`](imprenta/base-70x50-tdv1.pdf): base del TDV 1.
  - [`base-70x50-tdv2.pdf`](imprenta/base-70x50-tdv2.pdf): base del TDV 2.
  - [`vertical-70x50-tdv1.pdf`](imprenta/vertical-70x50-tdv1.pdf): vertical del TDV 1.
  - [`vertical-70x50-tdv2.pdf`](imprenta/vertical-70x50-tdv2.pdf): vertical del TDV 2.

## Diseños originales

Los SVG son el original de cada plafón. 1 unidad del SVG = 1 mm.

| Plafón | TDV 1 (izquierda) | TDV 2 (derecha) |
| --- | --- | --- |
| Base, tumbada sobre la mesa | [`base-70x50-tdv1.svg`](base-70x50-tdv1.svg) | [`base-70x50-tdv2.svg`](base-70x50-tdv2.svg) |
| Vertical, de pie detrás de la base | [`vertical-70x50-tdv1.svg`](vertical-70x50-tdv1.svg) | [`vertical-70x50-tdv2.svg`](vertical-70x50-tdv2.svg) |

Si se cambia un SVG, hay que regenerar los PDF con [`genera-pdf-imprenta.py`](genera-pdf-imprenta.py):

```bash
uv run genera-pdf-imprenta.py
```

El script exporta cada SVG con Inkscape, convierte los colores a CMYK con el perfil PSO Coated v3 (FOGRA51) y guarda los PDF como PDF/X-4, que es lo que pide la imprenta. Necesita Inkscape y [uv](https://docs.astral.sh/uv/). El perfil de color se descarga de eci.org la primera vez.

## Recreación del montaje

- [`recreacio-taula.png`](recreacio-taula.png): imagen del montaje sobre la mesa de 180 × 70 cm.
- [`recreacio-taula.svg`](recreacio-taula.svg): la misma recreación en vectorial. 1 unidad del SVG = 1 cm.

La recreación incrusta una copia de los plafones: no se actualiza sola cuando cambia un SVG.

[Volver a Zaragoza 2026](../readme.md)
