### Simple Calculator

import tkinter as tk

root = tk.Tk()
root.geometry('500x300')
root.title('Simple Calculator')
root.config(bg = 'Black')
display = tk.Entry(root,font=('Goudy Stout',18),bg='white',fg='black')
display.pack(padx=20,pady=20, fill ='x')

def click(values):
    display.insert(values)

def clear():
    display.delete(0,tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0,tk.END)
        display.insert(result)
        
    except:
        display.delete(0,tk.END)
        display.insert( 0,'Err')

frame = tk.Frame(root,bg ='white')
frame.pack()

buttons=[
("7",0,0),
("8",0,1),
("9",0,2),
("/",0,3),
("4",1,0),
("5",1,1),
("6",1,2),
("*",1,3),
("1",2,0),
("2",2,1),
("3",2,2),
("-",2,3),
(".",3,0),
("0",3,1),
("+",3,2)]

for text,row,column in buttons:
    if text in "+ -* /":
        color="orange"
    else:
        color="gray"
    tk.Button(frame,text=text,font=("Goudy Stout",18,"bold",),bg=color,fg="white").grid(row=row,column=column)

tk.Button(frame,text="c",font=("Goudy Stout",18,"bold"),bg="red",fg="white",command=clear).grid(row=3,column=3)
tk.Button(frame,text="=",font=("Goudy Stout",18,"bold"),bg="yellow",fg="black",command=calculate).grid(row=5,column=3)

tk.Button(root,text="Exit",font=("Goudy Stout",18,"bold"),bg="red",fg="white",command=root.destroy).pack(pady=20)

root.mainloop()