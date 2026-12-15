from tkinter import *


def calcular():
    saida.delete("1.0", END)

    try:
        n = int(entrada_n.get())
        lim = int(entrada_lim.get())
    except ValueError:
        saida.insert(END, "Digite só números inteiros!")
        return

    for i in range(1, lim + 1):
        resultado = n * i
        saida.insert(END, f"{n} x {i} = {resultado}\n")
    saida.insert(END, "\n")
    for i in range(1, lim + 1):
        resultado = n + i
        saida.insert(END, f"{n} + {i} = {resultado}\n")
    saida.insert(END, "\n")
    for i in range(1, lim + 1):
        resultado = n - i
        saida.insert(END, f"{n} - {i} = {resultado}\n")
    saida.insert(END, "\n")
    for i in range(1, lim + 1):
        resultado = n / i
        saida.insert(END, f"{n} / {i} = {resultado}\n")


janela = Tk()
janela.title("Calculadora")

Label(janela, text="Digite o número que você quer fazer a tabuada:").pack()
entrada_n = Entry(janela)
entrada_n.pack()

Label(janela, text="Digite até onde vai parar:").pack()
entrada_lim = Entry(janela)
entrada_lim.pack()

Button(janela, text="Calcular", command=calcular).pack()

saida = Text(janela, height=20, width=40)
saida.pack()

janela.mainloop()