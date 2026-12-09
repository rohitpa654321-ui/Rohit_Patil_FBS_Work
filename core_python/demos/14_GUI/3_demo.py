
import tkinter as tk

r=tk.Tk()
r.geometry("700x300")
r.title("Demo Tkinter uses ")
l1 = tk.Label(r,text="This is Demo", bg="orange", fg='black', font=12).grid(row=1,column=1)

entr = tk.Entry(r,show="*", bg="lightgrey",font=12)
entr.grid(row=2, column=1)
# entr.insert(0,"Enter")

def getData1():
    l2=tk.Label(r,text="Your Data is : " + entr.get(), bg="blue", fg="white").grid(row=3,column=1)

bt = tk.Button(r,text="Click me",command=getData1,bg="yellow").grid(row=2,column=2)

ch = tk.Checkbutton(r,text='I Agree', variable=vars).grid(row=5,column=3)
ch1 = tk.Checkbutton(r,text='I Agree', variable=vars).grid(row=6,column=3)
ch2 = tk.Checkbutton(r,text='I Agree', variable=vars).grid(row=7,column=3)

def getData():
    print(r.__getstate__())

bt2=tk.Button(r,text="Click me",command=getData, bg="yellow").grid(row=4, column=3)

gender = tk.StringVar()

tk.Radiobutton(text="Male" ,value="Male" ,fg="grey",bg="orange",variable=gender).grid(row=5,column=5)
tk.Radiobutton(text="Female" ,value="Female" ,fg="white",bg="orange",variable=gender).grid(row=6,column=5)

def showred():
    # print(gender.get())
    tk.Label(text="radio TEXt : " + gender.get()).grid(row=8,column=6)
tk.Button(text="check Redio" ,bg="blue",fg="yellow",font=100,command=showred).grid(row=7,column=5)

tk.Button(text="Distroy",bg="white",command=r.destroy).grid(row=1,column=5)
r.mainloop() 