# MiniBlog - simple desktop blog app using Tkinter
# Posts are saved in text files like username_title.txt

import os
import tkinter as tk
from tkinter import messagebox

# folder where all posts will be saved
folder = "posts"
if not os.path.exists(folder):
    os.mkdir(folder)


# ---------- Classes ----------

class User:
    def __init__(self, name):
        self.name = name


class Post:
    def __init__(self, user, title, content):
        self.user = user      # User object
        self.title = title
        self.content = content

    def get_filename(self):
        # file name format: username_title.txt
        return self.user.name + "_" + self.title + ".txt"

    def save(self):
        path = os.path.join(folder, self.get_filename())
        f = open(path, "w")
        f.write("Author: " + self.user.name + "\n")
        f.write("Title: " + self.title + "\n")
        f.write("-------------------------\n")
        f.write(self.content)
        f.close()


# ---------- Functions ----------

def save_post():
    name = name_entry.get().strip()
    title = title_entry.get().strip()
    content = content_text.get("1.0", tk.END).strip()

    # check empty fields
    if name == "" or title == "" or content == "":
        messagebox.showerror("Error", "Please fill all the fields!")
        return

    try:
        user = User(name)
        post = Post(user, title, content)
        post.save()
        messagebox.showinfo("Success", "Post saved successfully!")

        # clear the fields
        name_entry.delete(0, tk.END)
        title_entry.delete(0, tk.END)
        content_text.delete("1.0", tk.END)

        load_posts()
    except Exception:
        # for example if title has characters like / or ?
        messagebox.showerror("Error", "Could not save the post. Remove special characters from name/title.")


def load_posts():
    # fill the listbox with all saved files
    post_list.delete(0, tk.END)
    files = os.listdir(folder)
    for file in files:
        if file.endswith(".txt"):
            post_list.insert(tk.END, file)


def view_post():
    selected = post_list.curselection()
    if len(selected) == 0:
        messagebox.showerror("Error", "Please select a post first!")
        return

    filename = post_list.get(selected[0])
    path = os.path.join(folder, filename)

    try:
        f = open(path, "r")
        data = f.read()
        f.close()

        view_text.config(state="normal")
        view_text.delete("1.0", tk.END)
        view_text.insert(tk.END, data)
        view_text.config(state="disabled")
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")
        load_posts()


# ---------- GUI ----------

root = tk.Tk()
root.title("MiniBlog")
root.geometry("600x650")

# --- create post section ---
tk.Label(root, text="Create New Post", font=("Arial", 14, "bold")).pack(pady=5)

tk.Label(root, text="Your Name:").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Post Title:").pack()
title_entry = tk.Entry(root, width=40)
title_entry.pack()

tk.Label(root, text="Post Content:").pack()
content_text = tk.Text(root, width=50, height=6)
content_text.pack()

tk.Button(root, text="Save Post", command=save_post).pack(pady=5)

# --- view posts section ---
tk.Label(root, text="Saved Posts", font=("Arial", 14, "bold")).pack(pady=5)

post_list = tk.Listbox(root, width=50, height=6)
post_list.pack()

tk.Button(root, text="View Selected Post", command=view_post).pack(pady=5)

view_text = tk.Text(root, width=50, height=8, state="disabled")
view_text.pack()

load_posts()
root.mainloop()