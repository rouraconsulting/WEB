# Web nueva de Roura Consulting (diseño 2027)

Rediseño completo de la web con la misma marca (logotipo y colores Ultramar) y otra forma: rejilla editorial,
Schibsted Grotesk para titulares e interfaz, Source Serif 4 para leer y Archivo estrecha solo para cifras.
Fotos de Unsplash pasadas a los tonos de la marca (créditos en el aviso legal, apartado 7).

## Dónde está

- Vista previa: https://rouraconsulting.es/new-web/ (con `noindex`, fuera del sitemap).
- La web actual sigue en la raíz, sin cambios.

## Cómo se genera

    python3 _fuente/nueva/build_nueva.py              # escribe new-web/

Los textos (servicios, preguntas, legales, blog) salen de `_fuente/build.py` y `_fuente/articulos.py`,
así que un cambio de contenido allí aparece en las dos webs al regenerarlas.

- `rc.css`: estilos. `rc.template.js`: menú, cookies y Google Analytics, formularios e índices.
- `img/`: fotos ya tratadas y páginas de los PDF; `fotos.json` guarda sus tamaños.
- `fonts/`: tipografías (licencia SIL OFL, incluida). Source Serif 4 y Schibsted Grotesk vienen de
  google/fonts en GitHub, recortadas a latín y con sus funciones OpenType completas (versalitas `c2sc`,
  cifras elzevirianas `onum`, formas para mayúsculas `case`).

## Detalles que hace el generador

- Tipografía fina en todo el texto visible (función `typo`): espacio duro entre cifra y palabra
  («2 semanas», «45 %»), tras «art.» y en «ISO 27001», «SOC 2»…; raya corta en intervalos («2–3»);
  palabras de una letra unidas a la siguiente; siglas en versalitas dentro del texto en serif.
- Portadas del blog: cada artículo tiene color fijo y un pequeño diagrama que dibuja su cifra
  (`CV_COLOR` y `CV_SVG`). Para un artículo nuevo, añade su entrada en los dos.
- Movimiento solo donde explica algo (la cláusula anotada, el calendario y las cifras del informe),
  y nunca si el sistema pide reducir el movimiento.

## Pasarla a la web principal

1. `python3 _fuente/nueva/build_nueva.py --base /` (escribe en la raíz, con sitemap, robots y feed;
   sus recursos van en `assets/rc/`, así que no pisan los de la web actual).
2. Comprobar en local, borrar `new-web/` y subir a `main`.
3. Si se quiere, cambiar `build.py` para que no vuelva a generar las páginas antiguas.
