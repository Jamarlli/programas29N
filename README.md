<div align="center">

<img src="web/icono.png" width="88" alt="Programas 29N">

# Programas 29N

**Los programas electorales del 29N, ordenados por temas.**<br>
Qué propone cada partido sobre lo mismo, y dónde chocan, con el texto literal de su programa.

[Abrir la web](https://programas29n.jamarlli.workers.dev) · [Qué enseña](#-qué-enseña) · [Cómo funciona](#-cómo-funciona) · [Límites](#-límites) · [Segunda parte: Coalición 29N](https://github.com/Jamarlli/coalicion29N)

![programas](https://img.shields.io/badge/programas-28-9DB2D6)
![extractos](https://img.shields.io/badge/extractos-10.264-9DB2D6)
![idiomas](https://img.shields.io/badge/idiomas-es%20%7C%20ca%20%7C%20va%20%7C%20gl%20%7C%20eu-C4B5E8)
[![código](https://img.shields.io/badge/código-MIT-E6DCC4)](LICENSE)
[![datos](https://img.shields.io/badge/datos-CC%20BY%204.0-E6DCC4)](https://creativecommons.org/licenses/by/4.0/deed.es)

</div>

<p align="center">
  <a href="https://programas29n.jamarlli.workers.dev"><img src="docs/media/demo.gif" width="760" alt="Demo: Dónde chocan, la lista de temas, el tema Vivienda y una búsqueda en todos los programas"></a><br>
  <sub>▶️ <a href="docs/media/demo.mp4">Ver la demo en vídeo</a> (18 s)</sub>
</p>

---

> 📄 **No es lo que «dijo» un representante en una entrevista, sino lo que pone en su programa.** El texto de los partidos no se resume ni se corrige. Cada extracto lleva la página del PDF oficial del que sale.

## ✨ Qué enseña

| | Sección | Qué hay |
|---|---|---|
| 🗂️ | **Temas** | 17 temas y 111 subtemas. En cada subtema, lo que dice cada partido, uno al lado del otro. |
| ⚡ | **Dónde chocan** | 50 preguntas de contraste, como «¿Qué hacer con el IRPF?», con la postura de cada partido y la cita de su programa que la justifica. |
| 📚 | **Programas** | Cada programa entero, en su orden original, con enlace al PDF. |
| 🔎 | **Buscar** | En todos los programas a la vez. |

<p align="center">
  <img src="docs/media/donde-chocan.png" width="760" alt="Dónde chocan: la pregunta «¿Qué hacer con la Ley de Vivienda de 2023?», con la postura de cada partido y su cita literal">
</p>

Por defecto se comparan Frente Amplio, PSOE, PP y Vox; el resto se añade desde **Añadir partidos**, que también lista las candidaturas del BOE cuyo programa aún no está.

La web está en **castellano, catalán, valenciano, gallego y euskera**. Cada programa se puede leer en su idioma original o traducido; cada extracto traducido enlaza a su original.

## 🧭 Cómo funciona

**📄 PDF oficial** → **📝 Markdown** → **✂️ extractos con su página** → **🏷️ temas y choques** → **🌐 web**

1. Se descarga el programa oficial de cada partido y se convierte a Markdown. Un script comprueba que no se pierde texto del PDF.
2. Se trocea en extractos. Cada extracto guarda la página y su lugar en el índice del programa.
3. Un modelo de IA (Claude) escribe un titular corto por extracto, lo clasifica en un subtema y marca la postura del partido en las preguntas de «Dónde chocan», siguiendo instrucciones escritas.
4. Unos scripts validan el resultado: que todo extracto esté clasificado y que cada cita de «Dónde chocan» aparezca tal cual en su extracto.
5. Se genera la web, estática y sin dependencias.

## 📏 Criterios

- **El texto de los partidos es literal.** Cada extracto lleva su página del PDF oficial. Los PDF y su conversión están en el repositorio, para que todo se pueda comprobar.
- **No falta nada.** Todo el programa está repartido en extractos, y cada extracto está en algún subtema.
- **Lo que no es del partido se ve.** Los titulares, la clasificación y las marcas de «Dónde chocan» son nuestros, y en la web se distinguen a simple vista del texto citado. Las instrucciones que siguió la IA están en [`data/lotes/INSTRUCCIONES.md`](data/lotes/INSTRUCCIONES.md) y [`data/ejes/INSTRUCCIONES.md`](data/ejes/INSTRUCCIONES.md).
- **Todos los partidos se tratan igual**, en orden, tamaño y peso visual.

## 🚧 Límites

- **Las traducciones son automáticas.** Las hizo un modelo de IA y las revisó otra pasada independiente, extracto a extracto, siguiendo [`data/trad/INSTRUCCIONES.md`](data/trad/INSTRUCCIONES.md). Para citar a un partido, usa el original.
- **Los titulares y la clasificación pueden fallar.** Si ves un extracto mal puesto o una postura mal marcada, [abre una issue](https://github.com/Jamarlli/programas29N/issues).
- **Solo están los programas publicados.** Algunas candidaturas no publicaron programa; «Añadir partidos» lista el estado de cada una.

## ➡️ Segunda parte

Tras el 29N, PP y Vox suman mayoría absoluta. **[Coalición 29N](https://github.com/Jamarlli/coalicion29N)** toma de aquí sus extractos y cruza los dos programas: las medidas que proponen los dos, si se pueden aprobar, y dónde chocan.

## 🤝 Contribuir

Lo que más ayuda es **revisar**: un titular que no resume bien su extracto, un extracto en el subtema equivocado, una postura mal marcada o una traducción que dice otra cosa. [Abre una issue](https://github.com/Jamarlli/programas29N/issues) con el enlace al extracto.

---

<details>
<summary><strong>Ver en local y publicar</strong></summary>

Abre `dist/programas29N.html` en el navegador: es la web entera en un solo fichero (hay uno por idioma). También puedes servir la carpeta `web/`:

```sh
python -m http.server -d web
```

La web es estática y se sirve con Cloudflare Workers (`wrangler.jsonc` publica la carpeta `web/`; `web/_headers` pone las cabeceras de seguridad):

```sh
npx wrangler deploy
```

Las visitas se cuentan con Cloudflare Web Analytics, que no usa cookies ni guarda datos personales; el HTML de un solo fichero (`dist/`) va sin él. `robots.txt` y `sitemap.xml` están en `web/` para Google Search Console.

El ZIP con todos los PDF pesa más de los 25 MB que admite Cloudflare por fichero, así que va en la release `programas` de GitHub. `build_web.py` lo deja en `dist/programas-29n-pdf.zip`; si cambia algún PDF, hay que volver a subirlo:

```sh
gh release upload programas dist/programas-29n-pdf.zip --clobber -R Jamarlli/programas29N
```

</details>

<details>
<summary><strong>Estructura del repositorio</strong></summary>

| Carpeta | Qué hay |
|---|---|
| `web/` | La web: HTML, CSS y JavaScript sin framework. `data.js`, `data-<idioma>.js` y `descargas/` (el ZIP con todos los programas en Markdown) los genera `build_web.py`. |
| `dist/` | La web en un único HTML por idioma. |
| `pipeline/` | Los scripts que convierten los PDF en los datos de la web. |
| `descargas/` | Los PDF oficiales (y alguna página web) tal como los publicó cada partido. |
| `markdown/` | Cada programa convertido a Markdown. La cabecera dice de dónde sale el PDF, su SHA-256 y la fecha de descarga. |
| `data/` | Extractos, taxonomía de temas, clasificación, marcas de «Dónde chocan», traducciones (`trad/`, `i18n/`) y mapa de circunscripciones. |
| `candidaturas/` | Las 84 candidaturas proclamadas en el BOE y el estado del programa de cada una. |

</details>

<details>
<summary><strong>Pipeline</strong></summary>

Todo se ejecuta desde la raíz con `python -I`. Hace falta Python 3.11 con `pymupdf` y `pymupdf4llm`.

**Programas y extractos**

1. `candidaturas/programas-estado.py`: estado del programa de cada candidatura (`programas-estado.json`).
2. `pipeline/conv_uno.py <pdf> <salida.raw.md>`: convierte un PDF a Markdown en bruto.
3. `pipeline/limpia_uno.py <id> <bruto>`: limpieza general más la propia de cada partido (`pipeline/limpia/<id>.py`). Escribe `markdown/<CLAVE>_2026_programa.md`.
4. `pipeline/coverage.py <pdf> <md>`: comprueba que no se ha perdido texto.
5. `pipeline/segment.py`: trocea los programas en extractos con su página (`data/extractos.json`). Si cambia el PDF de un programa ya troceado, `pipeline/actualizar_extractos.py <id>` lo vuelve a trocear sin perder los ids.

**Clasificación y «Dónde chocan»**

6. `pipeline/lotes.py`: reparte los extractos en lotes para clasificarlos.
7. `pipeline/validar_clasif.py`: valida cada lote clasificado contra la taxonomía.
8. `pipeline/fusionar_clasif.py`: une los lotes en `data/clasificacion.json`.
9. `pipeline/ejes_candidatos.py`: prepara los extractos candidatos de cada pregunta de «Dónde chocan».
10. `pipeline/validar_ejes.py`: comprueba las marcas y que cada cita sea literal.

**Traducciones**

11. `pipeline/trad_lotes.py`: prepara los lotes de traducción (`data/trad/lotes/`).
12. `pipeline/validar_trad.py <lote>`: comprueba un lote traducido; `pipeline/aplicar_revision.py <lote>` aplica su revisión.
13. `pipeline/trad_fusionar.py`: junta los lotes validados y revisados en `data/trad/<idioma>.json`. `pipeline/trad_estado.py` dice qué falta.
14. `pipeline/i18n.py`: textos de la interfaz, los temas y las preguntas en cada idioma.

**Web**

15. `pipeline/mapa_ccaa.cjs`: genera el mapa de circunscripciones (Node; las dependencias están en la cabecera del script).
16. `pipeline/build_web.py .`: genera `web/data.js` y los de cada idioma.
17. `pipeline/bundle.py`: genera la web en un solo HTML por idioma en `dist/`.

Los cuatro primeros programas (PP, PSOE, Vox y Frente Amplio) se convirtieron con `conv.py`, `clean.py` y `finalize.py`, y se comprobaron con `verify.py`. Los demás usan `conv_uno.py` y `limpia_uno.py`. Junts publicó su programa solo como página web: `pipeline/junts_pdf.py` lo pasa a PDF.

</details>

## 📜 Licencias

| Qué | Licencia |
|---|---|
| **Código** (`web/`, `pipeline/` y los scripts) | [MIT](LICENSE) |
| **Datos propios** (titulares, clasificación, marcas de «Dónde chocan», taxonomía, mapa y listado de candidaturas) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es): puedes reutilizarlos citando la fuente |
| **Fuentes tipográficas** (Newsreader y Schibsted Grotesk, en `web/fonts/`) | [SIL Open Font License 1.1](web/fonts/). Se sirven desde la propia web, sin Google Fonts |
| **Los programas electorales** | Son de cada partido. Los PDF de `descargas/`, su conversión en `markdown/` el texto literal de los extractos y su traducción no están cubiertos por ninguna de las dos licencias; se incluyen para que todo se pueda comprobar |
