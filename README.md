# XPDF to Markdown

[English](README.en.md) · **Español**

![XPDF to Markdown](assets/screenshot.png)

Aplicación de escritorio para Windows que convierte archivos PDF a Markdown (.md) con una interfaz gráfica sencilla, sin usar la terminal. Está basada en [MarkItDown](https://github.com/microsoft/markitdown) de Microsoft, con modificaciones mínimas sobre el proyecto original: se añadió la aplicación de escritorio `app_gui.py` y su instalador para Windows.

## Qué hace

- Convierte un PDF a un archivo Markdown con el mismo nombre, guardado junto al PDF original (por ejemplo, `documento.pdf` → `documento.md`).
- Permite elegir el PDF con el botón **«Seleccionar PDF...»** o arrastrándolo y soltándolo sobre la ventana.
- Muestra una vista previa del Markdown generado en un panel con pestañas: **Vista previa** (texto plano), **Vista renderizada** (Markdown con formato) y **Páginas** (miniaturas de las páginas del PDF).
- Incluye un panel de información del documento (nombre, tamaño, número de páginas y metadatos como título, autor, asunto y fechas, cuando el PDF los trae).
- Permite buscar texto dentro del resultado, copiar todo el Markdown al portapapeles y guardarlo en otra ubicación con **«Guardar como...»**.
- Incluye un modo de depuración que muestra información técnica de la conversión.

La conversión la realiza la librería MarkItDown incluida en este repositorio (`packages/`), que además puede convertir otros formatos desde la línea de comandos o desde Python; la aplicación de escritorio XPDF to Markdown está pensada para PDF.

## Instalación

### Opción 1: instalador para Windows (recomendado)

1. Descarga `X-PDF-to-Markdown-Setup.exe` desde la carpeta [`dist-installer/`](dist-installer/).
2. Ejecuta el instalador y sigue el asistente. Se instala en tu carpeta de usuario (`%LOCALAPPDATA%\Programs\X-PDF to Markdown`) y crea accesos directos en el menú Inicio y, si lo marcas, en el escritorio. No necesita permisos de administrador.
3. Abre **X-PDF to Markdown** desde el menú Inicio.

### Opción 2: desde el código fuente

Requiere Python 3.10 o superior.

```bash
git clone https://github.com/cxbxcore/XPDF-to-Markdown.git
cd XPDF-to-Markdown
pip install -e "packages/markitdown[all]"
pip install customtkinter tkinterdnd2 PyMuPDF markdown
python app_gui.py
```

## Uso

1. Abre la aplicación.
2. Haz clic en **«Seleccionar PDF...»** o arrastra un archivo PDF a la ventana.
3. La conversión empieza automáticamente y el archivo `.md` se guarda junto al PDF.
4. Revisa el resultado en las pestañas de vista previa, páginas e información.
5. Si quieres, copia el Markdown con **«Copiar»** o guárdalo en otro sitio con **«Guardar como...»**.

## Estructura del repositorio

- `app_gui.py` — aplicación de escritorio XPDF to Markdown (interfaz gráfica).
- `installer.iss` — script del instalador para Windows (Inno Setup).
- `dist-installer/` — instalador compilado para Windows.
- `assets/screenshot.png` — captura de la aplicación.
- `packages/` — código de la librería MarkItDown (conversión de documentos a Markdown).

## Licencia

MIT. Consulta el archivo [LICENSE](LICENSE). MarkItDown es un proyecto de Microsoft; esta aplicación de escritorio se añadió sobre su código, manteniendo su atribución y licencia.

## Autor

**CXB & Dark Lord Releases**

- Instagram: [cxb.core](https://instagram.com/cxb.core)
- SoundCloud: [cxbxcore](https://soundcloud.com/cxbxcore)
- Spotify: [CXB](https://open.spotify.com/artist/5gcwcJitEUrfcz32kiSyIp)
- Linktree: [cxbxcore](https://linktr.ee/cxbxcore)
- TikTok: [cxbxcore](https://tiktok.com/@cxbxcore)
- X: [Iamcxb](https://twitter.com/Iamcxb)
- YouTube: [CXB](https://www.youtube.com/channel/UCDb-eTr3iWKXv0ukQEW-Azg)
- Discord: [Servidor de Discord](https://discord.gg/AdPUXS4cKF)

Apoya el proyecto: [PayPal](http://paypal.me/saul.dxsgn)
