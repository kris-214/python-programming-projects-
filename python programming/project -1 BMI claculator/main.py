import tkinter as tk
from tkinter import ttk, messagebox

from bmi import calculate_bmi
from database import save_record, get_records, delete_record, update_record
from graph import show_graph


def calculate():
    bmi, category = calculate_bmi(
        weight_entry.get(),
        height_entry.get()
    )

    if bmi is None:
        messagebox.showerror("Error", category)
        return

    result_label.config(
        text=f"BMI : {bmi}\nCategory : {category}"
    )

    save_record(
        name_entry.get(),
        float(weight_entry.get()),
        float(height_entry.get()),
        bmi,
        category
    )

    # Automatically clear the input fields after successful calculation/save
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)


def view_history():
    history = tk.Toplevel(root)
    history.title("BMI History")
    history.geometry("750x450")

    columns = ("ID", "Name", "Weight", "Height", "BMI", "Category")

    tree = ttk.Treeview(history, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=110)

    tree.pack(fill="both", expand=True)

    def load_data():
        tree.delete(*tree.get_children())
        for row in get_records():
            tree.insert("", tk.END, values=row)

    load_data()

    def delete_selected():
        selected = tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a record first.")
            return

        values = tree.item(selected[0])["values"]
        record_id = values[0]

        delete_record(record_id)
        load_data()

    def edit_selected():
        selected = tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a record.")
            return

        values = tree.item(selected[0])["values"]

        edit = tk.Toplevel(history)
        edit.title("Edit Record")
        edit.geometry("250x150")

        tk.Label(edit, text="Name").grid(row=0, column=0, padx=5, pady=5)
        name = tk.Entry(edit)
        name.insert(0, values[1])
        name.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(edit, text="Weight").grid(row=1, column=0, padx=5, pady=5)
        weight = tk.Entry(edit)
        weight.insert(0, values[2])
        weight.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(edit, text="Height").grid(row=2, column=0, padx=5, pady=5)
        height = tk.Entry(edit)
        height.insert(0, values[3])
        height.grid(row=2, column=1, padx=5, pady=5)

        def save_changes():
            try:
                w = float(weight.get())
                h = float(height.get())

                bmi = round(w / (h ** 2), 2)

                if bmi < 18.5:
                    category = "Underweight"
                elif bmi < 25:
                    category = "Normal"
                elif bmi < 30:
                    category = "Overweight"
                else:
                    category = "Obese"

                update_record(
                    values[0],
                    name.get(),
                    w,
                    h,
                    bmi,
                    category
                )

                load_data()
                edit.destroy()
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numeric values for Weight and Height.")

        tk.Button(
            edit,
            text="Save",
            command=save_changes,
            bg="green",
            fg="white"
        ).grid(row=3, column=0, columnspan=2, pady=10)

    # Frame containing the management buttons inside history window
    btn_frame = tk.Frame(history)
    btn_frame.pack(pady=10)

    tk.Button(
        btn_frame,
        text="Edit Selected",
        command=edit_selected,
        bg="orange",
        fg="white",
        width=15
    ).pack(side="left", padx=5)

    tk.Button(
        btn_frame,
        text="Delete Selected",
        command=delete_selected,
        bg="red",
        fg="white",
        width=15
    ).pack(side="left", padx=5)


# Initialize Root Window with Custom Modern Colors
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("450x600")  # Adjusted window height dynamically for new setup
root.configure(bg="#F5F7FA")
root.resizable(False, False)

# Styled Main Title
title = tk.Label(
    root,
    text="BMI Calculator",
    font=("Segoe UI", 22, "bold"),
    bg="#F5F7FA",
    fg="#2C3E50"
)
title.pack(pady=20)

# Styled Input Layout Fields
tk.Label(
    root,
    text="Name",
    bg="#F5F7FA",
    font=("Segoe UI", 11)
).pack()
name_entry = tk.Entry(
    root,
    font=("Segoe UI", 11),
    width=30
)
name_entry.pack(pady=5)

tk.Label(
    root,
    text="Weight (kg)",
    bg="#F5F7FA",
    font=("Segoe UI", 11)
).pack()
weight_entry = tk.Entry(
    root,
    font=("Segoe UI", 11),
    width=30
)
weight_entry.pack(pady=5)

tk.Label(
    root,
    text="Height (m)",
    bg="#F5F7FA",
    font=("Segoe UI", 11)
).pack()
height_entry = tk.Entry(
    root,
    font=("Segoe UI", 11),
    width=30
)
height_entry.pack(pady=5)

# Styled Action Buttons
calculate_btn = tk.Button(
    root,
    text="Calculate BMI",
    command=calculate,
    bg="#27AE60",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=22
)
calculate_btn.pack(pady=15)

history_btn = tk.Button(
    root,
    text="View History",
    command=view_history,
    bg="#2980B9",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=22
)
history_btn.pack(pady=5)

graph_btn = tk.Button(
    root,
    text="Show Graph",
    command=show_graph,
    bg="#8E44AD",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=22
)
graph_btn.pack(pady=5)

exit_btn = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="#E74C3C",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=22
)
exit_btn.pack(pady=5)

# Styled Dynamic Output Result Label
result_label = tk.Label(
    root,
    text="",
    bg="#F5F7FA",
    fg="#16A085",
    font=("Segoe UI", 15, "bold")
)
result_label.pack(pady=15)

root.mainloop()