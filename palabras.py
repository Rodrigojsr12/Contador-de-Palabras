import customtkinter as ctk

# --- Configuración Visual ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class ContadorPalabrasApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Configuración de la Ventana
        self.title("Analizador de Texto en Tiempo Real")
        self.geometry("650x500")
        self.minsize(500, 400)

        # 2. Creación de la Interfaz
        self.crear_interfaz()

    def crear_interfaz(self):
        # Título
        lbl_titulo = ctk.CTkLabel(self, text="Escribe o pega tu texto aquí", font=("Segoe UI", 20, "bold"))
        lbl_titulo.pack(pady=(20, 10))

        # Caja de Texto Principal
        self.caja_texto = ctk.CTkTextbox(self, font=("Segoe UI", 16), corner_radius=10, wrap="word")
        self.caja_texto.pack(padx=20, pady=10, fill="both", expand=True)

        # Panel de Estadísticas
        frame_stats = ctk.CTkFrame(self, height=60, corner_radius=10, fg_color="#1e1e1e")
        frame_stats.pack(padx=20, pady=(0, 20), fill="x")

        # Etiquetas de resultados
        fuente_stats = ("Segoe UI", 14, "bold")
        
        self.lbl_palabras = ctk.CTkLabel(frame_stats, text="Palabras: 0", font=fuente_stats, text_color="#3498db")
        self.lbl_palabras.pack(side="left", expand=True, pady=15)

        self.lbl_caracteres_con = ctk.CTkLabel(frame_stats, text="Caracteres: 0", font=fuente_stats, text_color="#2ecc71")
        self.lbl_caracteres_con.pack(side="left", expand=True, pady=15)

        self.lbl_caracteres_sin = ctk.CTkLabel(frame_stats, text="Sin espacios: 0", font=fuente_stats, text_color="#f1c40f")
        self.lbl_caracteres_sin.pack(side="left", expand=True, pady=15)

        # 3. La Magia: Enlazar el evento del teclado a la función
        # <KeyRelease> significa que la función se ejecuta justo al soltar cualquier tecla
        self.caja_texto.bind("<KeyRelease>", self.actualizar_estadisticas)

    def actualizar_estadisticas(self, event=None):
        # Extraemos todo el texto de la caja
        texto_actual = self.caja_texto.get("1.0", "end-1c")

        # Cálculos
        caracteres_totales = len(texto_actual)
        
        # Quitamos espacios y saltos de línea para el conteo estricto
        texto_sin_espacios = texto_actual.replace(" ", "").replace("\n", "")
        caracteres_estrictos = len(texto_sin_espacios)
        
        # Cortamos el texto por espacios para obtener una lista de palabras
        lista_palabras = texto_actual.split()
        total_palabras = len(lista_palabras)

        # Actualizamos la pantalla
        self.lbl_palabras.configure(text=f"Palabras: {total_palabras}")
        self.lbl_caracteres_con.configure(text=f"Caracteres: {caracteres_totales}")
        self.lbl_caracteres_sin.configure(text=f"Sin espacios: {caracteres_estrictos}")

# --- Arranque del Programa ---
if __name__ == "__main__":
    app = ContadorPalabrasApp()
    app.mainloop()
