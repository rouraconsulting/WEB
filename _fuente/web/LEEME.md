# Web de Roura Consulting

Web estática publicada en https://rouraconsulting.es con GitHub Pages (rama `main`, carpeta raíz).
Misma marca (logotipo y colores Ultramar) con rejilla editorial: Schibsted Grotesk para titulares
e interfaz, Source Serif 4 para leer y Archivo estrecha solo para cifras. Fotos de Unsplash pasadas
a los tonos de la marca (créditos en el aviso legal, apartado 7).

## Cómo se genera

    python3 _fuente/build.py                    # escribe la web en la raíz, con sitemap, robots y feed
    python3 _fuente/build.py --base /prueba/    # copia de prueba en /prueba/ (noindex, sin sitemap)

- `_fuente/contenido.py`: configuración (Google Analytics, webhook de formularios, enlace de reservas),
  servicios, preguntas frecuentes, cláusulas del art. 30 y textos legales.
- `_fuente/articulos.py`: artículos del blog. `_fuente/ingles.py`: la web en inglés, gemela de la castellana
  página por página (también los artículos traducidos).
- `_fuente/build.py`: plantillas de todas las páginas.
- `_fuente/web/rc.css`: estilos. `rc.template.js`: menú, cookies y Google Analytics, formularios,
  índices, barra de lectura y dibujos al entrar en pantalla.
- `_fuente/web/img/`: fotos ya tratadas y páginas de los PDF; `fotos.json` guarda sus tamaños.
- `_fuente/web/fonts/`: tipografías (licencia SIL OFL, incluida). Source Serif 4 y Schibsted Grotesk
  vienen de google/fonts en GitHub, recortadas a latín y con sus funciones OpenType completas
  (versalitas `c2sc`, cifras elzevirianas `onum`, formas para mayúsculas `case`).

Todo se copia a `assets/rc/`. Al cambiar estilos o script, sube `VER` en `build.py` para que el
navegador no use la versión guardada.

## Detalles que hace el generador

- Tipografía fina en todo el texto visible (función `typo`): espacio duro entre cifra y palabra
  («2 semanas», «45 %»), tras «art.» y en «ISO 27001», «SOC 2»…; raya corta en intervalos («2–3»);
  palabras de una letra unidas a la siguiente; siglas en versalitas dentro del texto en serif.
- Portadas del blog: cada artículo tiene color fijo y un pequeño diagrama que dibuja su cifra
  (`CV_COLOR` y `CV_SVG`). Para un artículo nuevo, añade su entrada en los dos.
- Movimiento solo donde explica algo (la cláusula anotada, el calendario y las cifras del informe),
  y nunca si el sistema pide reducir el movimiento.

## El portal

`_fuente/portal/` y `python3 _fuente/publica_portal.py` (ver la guía del portal). Usa las mismas
fuentes que la web, desde `assets/rc/fonts/`.

## Artículos programados y publicación automática

- Cada artículo tiene `date`. El generador solo publica los que tienen fecha de hoy o anterior (hora de
  Madrid): las páginas, el inicio, el blog, el sitemap, el feed y el selector ES/EN los ignoran hasta
  ese día. Para ver cómo quedaría la web otro día: `python3 _fuente/build.py --hoy 2027-01-12`
  (hazlo en una copia, porque escribe en la raíz).
- `.github/workflows/publicar.yml` (GitHub Actions) regenera la web cada mañana a las 07:05 (Madrid) y
  cada vez que se sube un cambio en `_fuente/`. Si hay cambios, los sube como `github-actions[bot]`.
  Antes de trabajar en local, haz `git pull`: el robot puede haber subido una publicación.
- Para añadir un artículo programado: un bloque en `articulos.py` y su gemelo en `ingles.py`
  (mismo `date`, campo `es` con el slug castellano), su portada en `CV_COLOR` y `CV_SVG` de `build.py`,
  y subir. Saldrá solo en su fecha.
