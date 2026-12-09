import tkinter as tk

# Root as window create
root = tk.Tk()
root.title("Tkinter Widgets")
root.geometry("400x450")

# frame create
frame = tk.Frame(root, bg="lightblue", padx=15, pady=15)    # pack or bound in a frame of block
frame.pack(fill="both", expand=True)

# create Label
label = tk.Label(frame, text="Enter Your Name")  # widget creation
label.pack(pady=5)  # Layout where to see


# create entry box
entry = tk.Entry(frame)   # used to create a single line text box for user input
entry.pack(pady=5)

entry.insert(0, "RoHit")  # insert() - insert text into the entry box at index 0
entry.bind("<Return>", lambda event: submit())  # bind() - bind the Return key to the submit function so user can press Enter to submit
entry.focus()  # focus() - set focus to the entry box so user can start typing immediately

entry.delete(0, 2)  # delete() - delete text from the entry box from index 0 to 2 
# entry.delete(0, tk.END)  # delete() - delete text from the entry box from index 0 to the end


# Create text-box for typing text
text_box = tk.Text(frame, height=5, width=30)  # Text widget as box for multi-line text input
text_box.pack(pady=10)


# Submit button
def submit():
    name = entry.get()                 # get() - getting user input      
    message = text_box.get("1.0",tk.END).strip()
    
    label.config(text=f"Welcome {name}!")  # change the label text    # Configure change the properties after creating widget
    print("Name:", name)             # print to console
    print("Message:", message)


# Button
button = tk.Button(frame, text="Submit", command=submit)     # Create a button widget which call the submit function when clicked
button.pack(pady=10)

destroy_button = tk.Button(frame, text="Destroy",font = ("Goudy Old Style", 12, "bold"), command=root.destroy, bg="yellow", fg="red")  # Create a button widget which call the destroy function when clickedd
destroy_button.pack(pady=10)

root.mainloop()   # mainloop() - opens window and keeps it running until user closes it
