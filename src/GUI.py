import tkinter as tk
from tkinter import messagebox

def mostrar_mensaje():
    messagebox.showinfo("Me cogi a tu vieja causa", "Ya has sido trolleado XD")

ventana = tk.Tk()
ventana.title("GUi")

label = tk.Label(ventana, text="Trolleado apa ajjajajajajajaja")
label.pack()

boton = tk.Button(ventana, text= "¿¿Has sido trolleado??")
boton.pack()

label = tk.Label(ventana, text = "¿Quieres ver tu sorpresa")
label.pack(pady=10)

boton = tk.Button(ventana, text = "Haz click aqui", command=mostrar_mensaje)
boton.pack(pady=10)

ventana.mainloop()