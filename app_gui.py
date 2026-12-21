import os
import subprocess
import tkinter as tk
from tkinter import messagebox, filedialog
from tkinterdnd2 import DND_FILES, TkinterDnD
from markitdown import MarkItDown

# Ruta por defecto dinamica (Documentos del usuario actual)
CARPETA_DESTINO = os.path.join(os.path.expanduser("~"), "Documents", "X PDF MARKITDOWN")

# Paleta estilo X-IA TEXT CLEANER (matrix: negro + verde)
BG = "#08090a"
BG_PANEL = "#0c0e0c"
BG_INPUT = "#0a0d0a"
GREEN = "#33ff66"
GREEN_BRIGHT = "#78ffa0"
GREEN_DIM = "#1f7d33"
GREEN_BORDER = "#1f5a2f"
GREEN_HOVER = "#143a1e"
RED_WARNING = "#ff6b6b"
FONT_MONO = ("Consolas", 10)
FONT_MONO_SMALL = ("Consolas", 9)
FONT_MONO_BOLD = ("Consolas", 10, "bold")

def procesar_conversion(rutas_archivos):
    """Procesa y convierte la lista de PDFs."""
    if not rutas_archivos:
        return

    os.makedirs(CARPETA_DESTINO, exist_ok=True)
    exitos = 0
    errores = []

    for filepath in rutas_archivos:
        filepath = filepath.strip("{}'\"")

        if not filepath.lower().endswith('.pdf'):
            continue

        try:
            nombre_base = os.path.splitext(os.path.basename(filepath))[0]

            md = MarkItDown()
            resultado = md.convert(filepath)

            # Guardado directo en la carpeta seleccionada (sin subcarpeta)
            ruta_md = os.path.join(CARPETA_DESTINO, f"{nombre_base}.md")
            with open(ruta_md, "w", encoding="utf-8") as f:
                f.write(resultado.text_content)

            exitos += 1
        except Exception as e:
            errores.append(f"{os.path.basename(filepath)}: {str(e)}")

    if exitos > 0:
        messagebox.showinfo("Exito", f"Se convirtieron {exitos} archivo(s).\n\nGuardados en:\n{CARPETA_DESTINO}")
    if errores:
        messagebox.showerror("Error", "\n".join(errores))

def seleccionar_archivos():
    archivos = filedialog.askopenfilenames(
        title="Seleccionar archivos PDF",
        filetypes=[("Archivos PDF", "*.pdf")]
    )
    if archivos:
        procesar_conversion(archivos)

def abrir_carpeta_destino():
    os.makedirs(CARPETA_DESTINO, exist_ok=True)
    subprocess.Popen(f'explorer "{CARPETA_DESTINO}"')

def cambiar_carpeta_destino():
    global CARPETA_DESTINO
    nueva_ruta = filedialog.askdirectory(title="Seleccionar carpeta de destino")
    if nueva_ruta:
        CARPETA_DESTINO = nueva_ruta
        lbl_destino.config(text=f"Destino actual: {CARPETA_DESTINO}")

def on_drop(event):
    rutas = root.tk.splitlist(event.data)
    procesar_conversion(rutas)

# Ventana Principal
root = TkinterDnD.Tk()
root.title("PDF TO MRKDWN - CXB")
root.geometry("560x320")
root.resizable(False, False)
root.configure(bg=BG)

# Panel superior de botones
frame_botones = tk.Frame(root, bg=BG_PANEL, highlightbackground=GREEN_BORDER, highlightthickness=1)
frame_botones.pack(fill="x")

btn_select = tk.Button(
    frame_botones, text="SELECT PDFs", font=FONT_MONO_BOLD,
    bg=BG, fg=GREEN_BRIGHT, relief="flat", cursor="hand2",
    activebackground=GREEN_HOVER, activeforeground=GREEN_BRIGHT,
    highlightbackground=GREEN_BORDER, highlightthickness=1,
    command=seleccionar_archivos
)
btn_select.pack(side="left", padx=6, pady=6, ipadx=8, ipady=4)

btn_open_folder = tk.Button(
    frame_botones, text="OPEN FOLDER", font=FONT_MONO_BOLD,
    bg=BG, fg=GREEN, relief="flat", cursor="hand2",
    activebackground=GREEN_HOVER, activeforeground=GREEN_BRIGHT,
    highlightbackground=GREEN_BORDER, highlightthickness=1,
    command=abrir_carpeta_destino
)
btn_open_folder.pack(side="left", padx=6, pady=6, ipadx=8, ipady=4)

btn_set_dest = tk.Button(
    frame_botones, text="SET DESTINATION FOLDER", font=FONT_MONO_BOLD,
    bg=BG, fg=GREEN, relief="flat", cursor="hand2",
    activebackground=GREEN_HOVER, activeforeground=GREEN_BRIGHT,
    highlightbackground=GREEN_BORDER, highlightthickness=1,
    command=cambiar_carpeta_destino
)
btn_set_dest.pack(side="left", padx=6, pady=6, ipadx=8, ipady=4)

# Etiqueta de ruta actual
lbl_destino = tk.Label(
    root, text=f"Destino actual: {CARPETA_DESTINO}", font=FONT_MONO_SMALL,
    bg=BG, fg=GREEN_DIM, wraplength=520, anchor="w", justify="left"
)
lbl_destino.pack(fill="x", padx=10, pady=(6, 4))

# Zona de arrastre
label = tk.Label(
    root, text="O arrastra tu archivo PDF aqui", font=FONT_MONO,
    bg=BG_INPUT, fg=GREEN, relief="groove", bd=1,
    highlightbackground=GREEN_BORDER, highlightthickness=1
)
label.pack(expand=True, fill="both", padx=10, pady=(0, 6))

label.drop_target_register(DND_FILES)
label.dnd_bind('<<Drop>>', on_drop)

# Barra de estado / autor
status = tk.Frame(root, bg=BG_PANEL, highlightbackground=GREEN_BORDER, highlightthickness=1)
status.pack(fill="x", side="bottom")
lbl_autor = tk.Label(
    status, text="Autor: CXB", font=FONT_MONO_SMALL,
    bg=BG_PANEL, fg=GREEN_DIM, anchor="w"
)
lbl_autor.pack(side="left", padx=10, pady=3)
lbl_hint = tk.Label(
    status, text="X-PDF TO MARKDOWN", font=FONT_MONO_SMALL,
    bg=BG_PANEL, fg=GREEN_DIM, anchor="e"
)
lbl_hint.pack(side="right", padx=10, pady=3)

root.mainloop()