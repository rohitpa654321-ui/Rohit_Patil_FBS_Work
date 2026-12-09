
import tkinter as tk

root = tk.Tk()
root.geometry('600x400')
root.title('Second Tkinter Project')

def hi():
    print('Botton Clicked')

btn = tk.Button(root,text = 'Click me' ,command= hi, bg='lightgrey' , fg='red', font=1 ).pack()

btn=tk.Button(root,text="Click me1" ,command=hi, bg="yellow", fg='blue', font=1122).pack(side="top")
btn=tk.Button(root,text="Click me2", command=hi, bg="yellow", fg='blue', font=1122).pack(side="bottom")


root. mainloop()