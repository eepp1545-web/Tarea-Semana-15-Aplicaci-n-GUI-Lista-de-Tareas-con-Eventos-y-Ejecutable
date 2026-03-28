import tkinter as tk
from tkinter import ttk

class AppTkinter:
    def __init__(self, servicio):
        self.servicio = servicio

        self.root = tk.Tk()
        self.root.title("Lista de Tareas")

        # Entrada
        self.entry = tk.Entry(self.root, width=40)
        self.entry.pack(pady=10)

        # Evento Enter
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Botones
        btn_frame = tk.Frame(self.root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Añadir Tarea", command=self.agregar_tarea).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Marcar Completada", command=self.completar_tarea).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Eliminar", command=self.eliminar_tarea).pack(side=tk.LEFT, padx=5)

        # Lista (Treeview)
        self.tree = ttk.Treeview(self.root, columns=("ID", "Descripción"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Descripción", text="Descripción")
        self.tree.pack(pady=10)

        # Evento doble clic
        self.tree.bind("<Double-1>", self.doble_click)

        # Estilo para tareas completadas
        self.tree.tag_configure("completado", foreground="gray")

    def agregar_tarea(self):
        descripcion = self.entry.get()
        if descripcion:
            self.servicio.agregar_tarea(descripcion)
            self.entry.delete(0, tk.END)
            self.actualizar_lista()

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def completar_tarea(self):
        seleccionado = self.tree.selection()
        if seleccionado:
            item = self.tree.item(seleccionado)
            id = item["values"][0]
            self.servicio.completar_tarea(id)
            self.actualizar_lista()

    def eliminar_tarea(self):
        seleccionado = self.tree.selection()
        if seleccionado:
            item = self.tree.item(seleccionado)
            id = item["values"][0]
            self.servicio.eliminar_tarea(id)
            self.actualizar_lista()

    def doble_click(self, event):
        self.completar_tarea()

    def actualizar_lista(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        for tarea in self.servicio.obtener_tareas():
            texto = tarea.descripcion
            tag = ""

            if tarea.completado:
                texto = "[Hecho] " + texto
                tag = "completado"

            self.tree.insert("", "end", values=(tarea.id, texto), tags=(tag,))

    def ejecutar(self):
        self.root.mainloop()