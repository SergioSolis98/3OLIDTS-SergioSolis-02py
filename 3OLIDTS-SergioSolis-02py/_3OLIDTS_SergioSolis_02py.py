import tkinter as ttk #Importaremos la libreria tkinter con el nombre ttk, nos servira para
                      #crear una ventana y los objetos, en python haremos todo en codigo 
                      #a diferencia de c# donde se hace con el diseñador de formularios

ventana = ttk.Tk()#Generamos la ventana
ventana.title("Parctica 02 Python")#Titulo de la ventana
ventana.geometry("520x480")#Tamaño de la ventana
Etiqueta1 = ttk.Label(ventana,text="Ingrese Nombre:")#Etiqueta que nos dira que ingresemos un nombre
Etiqueta1.place(x=120,y=100)#La posicion de nuestra etiqueta
entrada = ttk.Entry()#Entrada de texto donde el usuario ingresara su nombre
entrada.place(x=120,y=160, width=200)#La posicion y el ancho de la entrada de texto
btnAceptar = ttk.Button(text="Aceptar")#Boton que aceptara el nombre ingresado
btnAceptar.place(x=150,y=200)#La posicion del boton aceptar
btnCancelar = ttk.Button(text="Cancelar")#Boton que cancelara la accion
btnCancelar.place(x=280,y=200)#La posicion del boton cancelar
ventana.mainloop()#Iniciamos el bucle de la ventana, para que esta se muestre 
                  #y podamos interactuar con ella
