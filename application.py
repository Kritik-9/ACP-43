from tkinter import *
from tkinter import filedialog

def open_file():
    file_path = filedialog.askopenfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "r") as file:
            text_editor.delete("1.0", END)
            text_editor.insert("1.0", file.read())
        root.title(file_path)

def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_editor.get("1.0", END))
        root.title(file_path)
root = Tk()
root.title("Letter Writing Application")
root.geometry("500x400")
root.rowconfigure(1, weight=1)
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
open_button = Button(root, text="Open Letter", command=open_file)
open_button.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

save_button = Button(root, text="Save As...", command=save_file)
save_button.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
text_editor = Text(root, wrap=WORD)
text_editor.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

root.mainloop()