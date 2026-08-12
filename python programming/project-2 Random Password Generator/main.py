import tkinter as tk
from tkinter import messagebox
from password_generator import generate_password
from history import save_password, get_history, clear_history

# ---------- Functions ----------

def generate():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror("Error", "Password length should be at least 4.")
            return

        password = generate_password(
            length,
            upper_var.get(),
            lower_var.get(),
            digit_var.get(),
            symbol_var.get()
        )

        if password is None:
            messagebox.showerror("Error", "Select at least one character type.")
            return

        password_entry.config(state="normal")
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
        password_entry.config(state="readonly")

        strength = check_strength(password)
        strength_label.config(text=f"Strength: {strength}")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid password length.")


def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo("Copied", "Password copied to clipboard.")

def view_history():

    window = tk.Toplevel(root)

    window.title("Password History")

    window.geometry("500x300")

    text = tk.Text(window)

    text.pack(fill="both", expand=True)

    history = get_history()

    if history:
        for password in history:
            text.insert(tk.END, password)
    else:
        text.insert(tk.END, "No passwords generated.")
def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(not c.isalnum() for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Medium"
    else:
        return "Strong"


# ---------- Window ----------

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("450x500")
root.resizable(False, False)
root.configure(bg="#F4F6F7")

title = tk.Label(
    root,
    text="Random Password Generator",
    font=("Segoe UI", 18, "bold"),
    bg="#F4F6F7"
)
title.pack(pady=15)

tk.Label(
    root,
    text="Password Length",
    bg="#F4F6F7",
    font=("Segoe UI", 11)
).pack()

length_entry = tk.Entry(root, width=20, font=("Segoe UI", 11))
length_entry.insert(0, "12")
length_entry.pack(pady=5)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Uppercase", variable=upper_var, bg="#F4F6F7").pack(anchor="w", padx=120)
tk.Checkbutton(root, text="Lowercase", variable=lower_var, bg="#F4F6F7").pack(anchor="w", padx=120)
tk.Checkbutton(root, text="Numbers", variable=digit_var, bg="#F4F6F7").pack(anchor="w", padx=120)
tk.Checkbutton(root, text="Symbols", variable=symbol_var, bg="#F4F6F7").pack(anchor="w", padx=120)

tk.Button(
    root,
    text="Generate Password",
    command=generate,
    bg="#27AE60",
    fg="white",
    width=20,
    font=("Segoe UI", 11, "bold")
).pack(pady=20)

password_entry = tk.Entry(
    root,
    width=30,
    justify="center",
    font=("Consolas", 13),
    state="readonly"
)
password_entry.pack(pady=5)

strength_label = tk.Label(
    root,
    text="Strength: ",
    bg="#F4F6F7",
    font=("Segoe UI", 11, "bold")
)
strength_label.pack(pady=10)

tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    bg="#3498DB",
    fg="white",
    width=20,
    font=("Segoe UI", 11, "bold")
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="#E74C3C",
    fg="white",
    width=20,
    font=("Segoe UI", 11, "bold")
).pack(pady=10)

tk.Button(
    root,
    text="View History",
    command=view_history,
    bg="#8E44AD",
    fg="white",
    width=20,
    font=("Segoe UI",11,"bold")
).pack(pady=5)

root.mainloop()