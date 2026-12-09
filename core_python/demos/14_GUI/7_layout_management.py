import tkinter as tk

root = tk.Tk()
root.title("Layout Management")
root.geometry("500x400")

# Frame 1: pack()
frame1 = tk.Frame(root, bg="lightblue")
frame1.pack(fill="x", padx=10, pady=10)

tk.Label(frame1, text="PACK Layout").pack()
tk.Button(frame1, text="Button 1").pack(side="left")
tk.Button(frame1, text="Button 2").pack(side="right")

# Frame 2: grid()
frame2 = tk.Frame(root)
frame2.pack(pady=10)

tk.Label(frame2, text="Username").grid(row=0, column=0)
tk.Entry(frame2).grid(row=0, column=1)

tk.Label(frame2, text="Password").grid(row=1, column=0)
tk.Entry(frame2, show="*").grid(row=1, column=1)

# Frame 3: place()
frame3 = tk.Frame(root, height=100)
frame3.pack(fill="x", pady=10)

tk.Button(
    frame3,
    text="Submit"
).place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()