# Tangible Data Viz Zaragoza 2026

Carpeta de trabajo para diseño y materiales.

Condicionante: Tengo que transportarlo en AVE y el tamaño máximo del equipaje es 85 × 55 × 35 cm.

## Piezas Lego

Pedido en [Pick a Brick](https://www.lego.com/es-es/pick-and-build/pick-a-brick?category=4).

| Imagen | Pieza | Color | N.º ref. | Cantidad | Precio |
| --- | --- | --- | --- | ---: | ---: |
| ![Base plate 16x32 azul](piezas/4226002.jpg) | Base plate 16x32 (25.4 x 0.3 x 12.7 cm) | Azul | 4226002 | 2 | 10,40 € |
| ![Plate 4x4 azul oscuro](piezas/6027625.jpg) | Plate 4x4 | Azul oscuro | 6027625 | 130 | 31,20 € |
| ![Plate 4x4 azul](piezas/4243815.jpg) | Plate 4x4 | Azul | 4243815 | 130 | 31,20 € |
| ![Plate 4x4 turquesa](piezas/6141594.jpg) | Plate 4x4 | Turquesa | 6141594 | 130 | 31,20 € |
| ![Plate 4x4 blanco](piezas/4243812.jpg) | Plate 4x4 | Blanco | 4243812 | 130 | 31,20 € |
| ![Tile 4x4 blanco, liso](piezas/6400128.jpg) | Tile 4x4 (lisa, sin tacos) | Blanco | 6400128 | 8 | 4,72 € |
| | **Total** | | | **530** | **139,92 €** |

## Montaje

Se despliegan dos TDV, uno al lado del otro, sobre una mesa de 180 × 70 cm con mantel negro. Cada TDV tiene dos plafones de foam del mismo tamaño, 70 cm de ancho × 50 cm de alto:

- **Plafón base:** va tumbado sobre la mesa. Sobre él se pega la base LEGO y se coloca el cuenco con las piezas. Delante queda sitio para las preguntas en braille y texto.
- **Plafón vertical:** va de pie justo detrás de la base. Lleva el logotipo y las instrucciones en lectura fácil.

Los dos plafones se unen con cinta por detrás, a modo de bisagra. El vertical se sostiene con piezas de foam pegadas por detrás, perpendiculares al plafón.

![Recreación del montaje: una mesa con mantel negro y los dos TDV, uno al lado del otro. Cada uno tiene un plafón vertical azul oscuro con el logotipo a11yconf Zaragoza 2026, su número y tres pasos de instrucciones, y delante un plafón base del mismo ancho. Una banda turquesa claro continúa del plafón vertical a la base; sobre ella hay una base LEGO azul con cuatro torres de piezas de color azul oscuro, azul, turquesa y blanco, y un cuenco blanco con piezas. La parte delantera de cada base es azul oscuro, con el número del TDV y el símbolo de la conferencia.](Plafones/recreacio-taula.png)

La recreación está a escala. La altura de las torres y el tamaño del cuenco son un ejemplo.

## Diseño de los plafones

Los cuatro plafones comparten diseño para que base y vertical se lean como una sola pieza plegada: de arriba abajo, azul oscuro, turquesa claro, turquesa claro y azul oscuro. Los plafones del TDV 2 son el espejo de los del TDV 1.

Plafón vertical:

- Logotipo a11yconf Zaragoza 2026 en el lado exterior.
- Número del TDV en un círculo blanco, con el texto "Tangible Data Viz", en el lado interior. Junto a él se pegará el QR.
- Tres pasos en lectura fácil, con pictograma.
- Banda turquesa claro en los 16,5 cm inferiores, sin texto: es el fondo de las torres.

Plafón base:

- Franja turquesa claro en los 20 cm del fondo, con las guías para pegar la base LEGO (centrada) y un círculo que marca el sitio del cuenco (en el lado exterior).
- Zona azul oscuro delante, donde se pegarán las preguntas en braille y texto.
- Número del TDV y símbolo de la conferencia con la dirección a11yconf.com en las esquinas delanteras.

Colores: azul oscuro `#162B42`, azul `#256493`, turquesa `#5CD3DB` y turquesa claro `#B8DEE3`.

## Archivos

En la carpeta [`Plafones`](Plafones/):

| Archivo | Contenido |
| --- | --- |
| `base-70x50-tdv1.svg`, `base-70x50-tdv2.svg` | Plafones base. 1 unidad del SVG = 1 mm. |
| `vertical-70x50-tdv1.svg`, `vertical-70x50-tdv2.svg` | Plafones verticales. 1 unidad del SVG = 1 mm. |
| `recreacio-taula.svg`, `recreacio-taula.png` | Recreación del montaje sobre la mesa. 1 unidad del SVG = 1 cm. |
| `imprenta/*.pdf` | Los cuatro plafones listos para imprimir: PDF vectorial a tamaño real, con los textos convertidos a trazados. |
| `imprenta/instruccions-impremta.md` | Instrucciones para la imprenta (en catalán). |

Los SVG son el original. Si se cambia alguno, hay que regenerar su PDF con Inkscape:

```bash
/Applications/Inkscape.app/Contents/MacOS/inkscape base-70x50-tdv1.svg \
  --export-type=pdf \
  --export-text-to-path \
  --export-filename=imprenta/base-70x50-tdv1.pdf
```

La recreación incrusta una copia de los plafones: no se actualiza sola cuando cambia un SVG.

## Pendiente

- Preguntas en braille y texto, para pegar en la zona delantera de cada base.
- Códigos QR, para pegar en los plafones verticales.
- Confirmar con la imprenta el grosor del foam y las piezas de soporte.
