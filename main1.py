import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog


# Main window
root = tk.Tk()
root.title("My Personal Text Editor")
root.geometry("800x600")

# Text area
text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 12),
    undo=True,  # Enables undo and redo
)
text.pack(expand=True, fill=tk.BOTH)


# File functions
def new_file():
    text.delete("1.0", tk.END)


def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")],
    )
    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                text.delete("1.0", tk.END)
                text.insert(tk.END, file.read())
        except OSError as error:
            messagebox.showerror("Open File", f"Could not open the file:\n{error}")


def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")],
    )
    if file_path:
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(text.get("1.0", "end-1c"))
            messagebox.showinfo("Info", "File saved successfully")
        except OSError as error:
            messagebox.showerror("Save File", f"Could not save the file:\n{error}")


# Edit functions
def undo():
    try:
        text.edit_undo()
    except tk.TclError:
        pass  # Nothing to undo


def redo():
    try:
        text.edit_redo()
    except tk.TclError:
        pass  # Nothing to redo


def cut():
    text.event_generate("<<Cut>>")


def copy():
    text.event_generate("<<Copy>>")


def paste():
    text.event_generate("<<Paste>>")


def select_all():
    text.tag_add(tk.SEL, "1.0", "end-1c")
    text.mark_set(tk.INSERT, "1.0")
    text.see(tk.INSERT)
    return "break"


def find_text():
    search_for = simpledialog.askstring("Find", "Enter text to find:", parent=root)
    if not search_for:
        return

    text.tag_remove("find_match", "1.0", tk.END)
    start = "1.0"

    while True:
        position = text.search(search_for, start, stopindex=tk.END)
        if not position:
            break
        end = f"{position}+{len(search_for)}c"
        text.tag_add("find_match", position, end)
        start = end

    text.tag_config("find_match", background="yellow", foreground="black")
    first_match = text.tag_ranges("find_match")
    if first_match:
        text.mark_set(tk.INSERT, first_match[0])
        text.see(first_match[0])
    else:
        messagebox.showinfo("Find", f'"{search_for}" was not found.')


def replace_text():
    search_for = simpledialog.askstring(
        "Replace", "Enter the text to find:", parent=root
    )
    if not search_for:
        return

    replace_with = simpledialog.askstring(
        "Replace", "Replace it with:", parent=root
    )
    if replace_with is None:
        return

    count = 0
    start = "1.0"

    while True:
        position = text.search(search_for, start, stopindex=tk.END)
        if not position:
            break
        end = f"{position}+{len(search_for)}c"
        text.delete(position, end)
        text.insert(position, replace_with)
        start = f"{position}+{len(replace_with)}c"
        count += 1

    messagebox.showinfo("Replace", f"Replaced {count} occurrence(s).")


# Menu bar
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

edit_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Undo", command=undo)
edit_menu.add_command(label="Redo", command=redo)
edit_menu.add_separator()
edit_menu.add_command(label="Cut", command=cut)
edit_menu.add_command(label="Copy", command=copy)
edit_menu.add_command(label="Paste", command=paste)
edit_menu.add_command(label="Select All", command=select_all)
edit_menu.add_separator()
edit_menu.add_command(label="Find", command=find_text)
edit_menu.add_command(label="Replace", command=replace_text)

# Keep Ctrl+A working for Select All
root.bind_all("<Control-a>", lambda event: select_all())
root.bind_all("<Control-A>", lambda event: select_all())

root.mainloop()