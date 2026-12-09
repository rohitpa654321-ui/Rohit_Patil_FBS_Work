### 

import tkinter as tk

root = tk.Tk()  
root.geometry("600x300")
root.title("My First Tkinter Project")
# lab1 = tk.Label(root,text="This is my First GUI Program")
# lab2 = tk.Label(root,text="I am Lable 2")

up=tk.Label(root,text="Top")
bot=tk.Label(root,text="Bottom")
left=tk.Label(root,text="Left")
right=tk.Label(root,text="Right", bg = 'red', fg = 'yellow')

# up.pack(side = 'top', padx='14' ,pady='30', fill='x')
# bot.pack(side = 'bottom')
# left.pack(side = 'left')
# right.pack(side = 'right')

up.grid( row=1, column=1)
right.grid( row=1, column=2)
left.grid( row=2, column=1)
bot.grid( row=2, column=2)

# lab1.pack()
# lab2.pack()
root.mainloop()
