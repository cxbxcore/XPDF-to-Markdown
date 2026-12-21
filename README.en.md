# XPDF to Markdown

**English** · [Español](README.md)

![XPDF to Markdown](assets/screenshot.png)

A Windows desktop app that converts PDF files to Markdown (.md) through a simple graphical interface, with no terminal needed. It is based on Microsoft's [MarkItDown](https://github.com/microsoft/markitdown), with minimal changes to the original project: the `app_gui.py` desktop app and its Windows installer were added.

## What it does

- Converts a PDF into a Markdown file with the same name, saved next to the original PDF (for example, `document.pdf` → `document.md`).
- Lets you pick the PDF with the **"Select PDF..."** button or by dragging and dropping it onto the window.
- Shows a preview of the generated Markdown in tabbed panels: **Preview** (plain text), **Rendered view** (formatted Markdown), and **Pages** (thumbnails of the PDF pages).
- Includes a document info panel (name, size, page count, and metadata such as title, author, subject, and dates when the PDF provides them).
- Lets you search within the result, copy all the Markdown to the clipboard, and save it elsewhere with **"Save as..."**.
- Includes a debug mode that shows technical details of the conversion.

The conversion is done by the MarkItDown library included in this repository (`packages/`), which can also convert other formats from the command line or from Python; the XPDF to Markdown desktop app is made for PDF.

## Installation

### Option 1: Windows installer (recommended)

1. Download `X-PDF-to-Markdown-Setup.exe` from the [`dist-installer/`](dist-installer/) folder.
2. Run the installer and follow the wizard. It installs into your user folder (`%LOCALAPPDATA%\Programs\X-PDF to Markdown`) and creates shortcuts in the Start menu and, if you check the option, on the desktop. No administrator rights are needed.
3. Open **X-PDF to Markdown** from the Start menu.

### Option 2: from source

Requires Python 3.10 or later.

```bash
git clone https://github.com/cxbxcore/XPDF-to-Markdown.git
cd XPDF-to-Markdown
pip install -e "packages/markitdown[all]"
pip install customtkinter tkinterdnd2 PyMuPDF markdown
python app_gui.py
```

## Usage

1. Open the app.
2. Click **"Select PDF..."** or drag a PDF file onto the window.
3. Conversion starts automatically and the `.md` file is saved next to the PDF.
4. Review the result in the preview, pages, and info tabs.
5. Copy the Markdown with **"Copy"** or save it somewhere else with **"Save as..."** if you want.

## Repository structure

- `app_gui.py` — the XPDF to Markdown desktop app (graphical interface).
- `installer.iss` — Windows installer script (Inno Setup).
- `dist-installer/` — compiled Windows installer.
- `assets/screenshot.png` — app screenshot.
- `packages/` — the MarkItDown library source (document-to-Markdown conversion).

## License

MIT. See the [LICENSE](LICENSE) file. MarkItDown is a Microsoft project; this desktop app was added on top of its code, keeping its attribution and license.

## Author

**CXB & Dark Lord Releases**

- Instagram: [cxb.core](https://instagram.com/cxb.core)
- SoundCloud: [cxbxcore](https://soundcloud.com/cxbxcore)
- Spotify: [CXB](https://open.spotify.com/artist/5gcwcJitEUrfcz32kiSyIp)
- Linktree: [cxbxcore](https://linktr.ee/cxbxcore)
- TikTok: [cxbxcore](https://tiktok.com/@cxbxcore)
- X: [Iamcxb](https://twitter.com/Iamcxb)
- YouTube: [CXB](https://www.youtube.com/channel/UCDb-eTr3iWKXv0ukQEW-Azg)
- Discord: [Discord server](https://discord.gg/AdPUXS4cKF)

Support the project: [PayPal](http://paypal.me/saul.dxsgn)
