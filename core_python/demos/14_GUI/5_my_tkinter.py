import tkinter as tk

root = tk.Tk()

root.title("AI Application")
root.geometry("400x400")
root.configure(bg="lightblue")
# root.resizable(False, False)  
root.minsize(400, 300)
# root.maxsize(800, 600)
root.attributes('-fullscreen', True)

button = tk.Button(root, text="Destroy", command=root.destroy)
button.pack(pady=20)

root.mainloop()