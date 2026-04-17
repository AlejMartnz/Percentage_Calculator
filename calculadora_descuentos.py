import tkinter as tk
from tkinter import ttk, messagebox


class CalculadoraPorcentajesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Porcentajes y Descuentos")
        self.root.geometry("620x420")
        self.root.minsize(580, 380)

        self.configurar_estilo()
        self.crear_interfaz()

    def configurar_estilo(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("Titulo.TLabel", font=("Segoe UI", 16, "bold"))
        style.configure("Subtitulo.TLabel", font=("Segoe UI", 11, "bold"))
        style.configure("Resultado.TLabel", font=("Segoe UI", 11))
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TEntry", font=("Segoe UI", 10))

    def crear_interfaz(self):
        contenedor = ttk.Frame(self.root, padding=16)
        contenedor.pack(fill="both", expand=True)

        titulo = ttk.Label(
            contenedor,
            text="Calculadora de Porcentajes y Descuentos",
            style="Titulo.TLabel"
        )
        titulo.pack(pady=(0, 12))

        notebook = ttk.Notebook(contenedor)
        notebook.pack(fill="both", expand=True)

        self.tab_descuentos = ttk.Frame(notebook, padding=16)
        self.tab_porcentajes = ttk.Frame(notebook, padding=16)

        notebook.add(self.tab_descuentos, text="Descuentos")
        notebook.add(self.tab_porcentajes, text="Porcentajes")

        self.crear_tab_descuentos()
        self.crear_tab_porcentajes()

    def crear_tab_descuentos(self):
        ttk.Label(
            self.tab_descuentos,
            text="Calcular precio final con descuento",
            style="Subtitulo.TLabel"
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        ttk.Label(self.tab_descuentos, text="Precio original:").grid(row=1, column=0, sticky="w", pady=6)
        self.entry_precio = ttk.Entry(self.tab_descuentos, width=25)
        self.entry_precio.grid(row=1, column=1, sticky="ew", pady=6)

        ttk.Label(self.tab_descuentos, text="Descuento (%):").grid(row=2, column=0, sticky="w", pady=6)
        self.entry_descuento = ttk.Entry(self.tab_descuentos, width=25)
        self.entry_descuento.grid(row=2, column=1, sticky="ew", pady=6)

        frame_botones = ttk.Frame(self.tab_descuentos)
        frame_botones.grid(row=3, column=0, columnspan=2, pady=14, sticky="ew")

        ttk.Button(frame_botones, text="Calcular", command=self.calcular_descuento).pack(side="left", padx=(0, 8))
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_descuentos).pack(side="left")

        self.lbl_monto_descuento = ttk.Label(self.tab_descuentos, text="Monto descontado: --", style="Resultado.TLabel")
        self.lbl_monto_descuento.grid(row=4, column=0, columnspan=2, sticky="w", pady=6)

        self.lbl_precio_final = ttk.Label(self.tab_descuentos, text="Precio final: --", style="Resultado.TLabel")
        self.lbl_precio_final.grid(row=5, column=0, columnspan=2, sticky="w", pady=6)

        self.tab_descuentos.columnconfigure(1, weight=1)

    def crear_tab_porcentajes(self):
        ttk.Label(
            self.tab_porcentajes,
            text="Calcular qué porcentaje representa un valor sobre otro",
            style="Subtitulo.TLabel"
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        ttk.Label(self.tab_porcentajes, text="Valor parcial:").grid(row=1, column=0, sticky="w", pady=6)
        self.entry_parcial = ttk.Entry(self.tab_porcentajes, width=25)
        self.entry_parcial.grid(row=1, column=1, sticky="ew", pady=6)

        ttk.Label(self.tab_porcentajes, text="Valor total:").grid(row=2, column=0, sticky="w", pady=6)
        self.entry_total = ttk.Entry(self.tab_porcentajes, width=25)
        self.entry_total.grid(row=2, column=1, sticky="ew", pady=6)

        frame_botones = ttk.Frame(self.tab_porcentajes)
        frame_botones.grid(row=3, column=0, columnspan=2, pady=14, sticky="ew")

        ttk.Button(frame_botones, text="Calcular", command=self.calcular_porcentaje).pack(side="left", padx=(0, 8))
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_porcentajes).pack(side="left")

        self.lbl_resultado_porcentaje = ttk.Label(
            self.tab_porcentajes,
            text="Resultado: --",
            style="Resultado.TLabel"
        )
        self.lbl_resultado_porcentaje.grid(row=4, column=0, columnspan=2, sticky="w", pady=6)

        self.tab_porcentajes.columnconfigure(1, weight=1)

    def calcular_descuento(self):
        try:
            precio = float(self.entry_precio.get())
            descuento = float(self.entry_descuento.get())

            if precio < 0 or descuento < 0:
                raise ValueError("No se permiten valores negativos.")

            monto_descuento = precio * (descuento / 100)
            precio_final = precio - monto_descuento

            self.lbl_monto_descuento.config(text=f"Monto descontado: {monto_descuento:,.2f}")
            self.lbl_precio_final.config(text=f"Precio final: {precio_final:,.2f}")

        except ValueError:
            messagebox.showerror(
                "Error de entrada",
                "Ingresa números válidos y no negativos."
            )

    def calcular_porcentaje(self):
        try:
            parcial = float(self.entry_parcial.get())
            total = float(self.entry_total.get())

            if parcial < 0 or total <= 0:
                raise ValueError("Valores inválidos.")

            porcentaje = (parcial / total) * 100
            self.lbl_resultado_porcentaje.config(
                text=f"Resultado: {porcentaje:.2f}%"
            )

        except ValueError:
            messagebox.showerror(
                "Error de entrada",
                "Ingresa números válidos. El total debe ser mayor que cero."
            )

    def limpiar_descuentos(self):
        self.entry_precio.delete(0, tk.END)
        self.entry_descuento.delete(0, tk.END)
        self.lbl_monto_descuento.config(text="Monto descontado: --")
        self.lbl_precio_final.config(text="Precio final: --")

    def limpiar_porcentajes(self):
        self.entry_parcial.delete(0, tk.END)
        self.entry_total.delete(0, tk.END)
        self.lbl_resultado_porcentaje.config(text="Resultado: --")


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraPorcentajesApp(root)
    root.mainloop()
