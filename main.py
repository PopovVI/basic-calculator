from tkinter import *

def iks():
    a = float(entry.get())
    return a

def igrik():
    a = float(entry2.get())
    return a

def plus():
    a = iks() + igrik()
    entry3.delete(0,END)
    entry3.insert(0,a)

def minus():
    a = iks() - igrik()
    entry3.delete(0, END)
    entry3.insert(0,a)

def prois():
    a = iks() * igrik()
    entry3.delete(0, END)
    entry3.insert(0,a)

def delen():
    a = iks() / igrik()
    entry3.delete(0, END)
    entry3.insert(0,a)

okno = Tk() # создаем ыter
okno.title("Калькулятор 1.0") # устанавливаем заголовок окна
okno.geometry("450x300") # устанавливаем размеры окна
label = Label(text="Введите переменную Х:") # создаем текстовую метку
label.place(height=20, width=200, x = 0, y = 10) # размещаем метку в окне
label2 = Label(text="Введите переменную Y:") # создаем текстовую метку
label2.place(height=20, width=200, x = 0, y = 55) # размещаем метку в окне
label3 = Label(text="Результат:") # создаем текстовую метку
label3.place(height=20, width=200, x = 0, y = 125) # размещаем метку в окне

entry=Entry(width=30) # Х
entry.place(height=30, width=120, x = 200, y = 5)
entry2=Entry(width=50) # Y
entry2.place(height=30, width=120, x = 200, y = 50)
entry3=Entry(width=50) # =
entry3.place(height=30, width=120, x = 200, y = 120)

button=Button(text="Сложение",command=plus)
button.place(height=30, width=90, x = 30, y = 200)
button2=Button(text="Вычитание",command=minus)
button2.place(height=30, width=90, x = 130, y = 200)
button3=Button(text="Произведение",command=prois)
button3.place(height=30, width=90, x = 230, y = 200)
button4=Button(text="Деление",command=delen)
button4.place(height=30, width=90, x = 330, y = 200)

def exit():
    okno.destroy()
button5=Button(text="Выйти",command=exit)
button5.place(height=30, width=90, x = 330, y = 250)

okno.mainloop()

