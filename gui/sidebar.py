import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

import db


def display_sidebar(parent, on_select):
    frame = tk.Frame(parent, bg="white", width=250)

    title_label = tk.Label(frame, text="Studieplanner", font=("Arial", 18, "bold"))
    title_label.pack(fill="x", padx=20, pady=10)

    # lijn
    ttk.Separator(frame, orient="horizontal").pack(fill="x")

    add_button = tk.Button(frame, text="+ Nieuwe module", command=lambda: open_module_form())
    add_button.pack(side="bottom", fill="x", padx=10, pady=10)

    list = tk.Listbox(frame, exportselection=False, width=25, borderwidth=0, highlightthickness=0)
    list.pack(fill="both", expand=True)

    module_ids = []

    def get_selected_id():
        selection = list.curselection()
        return module_ids[selection[0]] if selection else None

    def edit_selected():
        module_id = get_selected_id()
        if module_id is not None:
            open_module_form(db.get_module(module_id))

    def delete_selected():
        module_id = get_selected_id()
        if module_id is None:
            return
        module = db.get_module(module_id)
        if messagebox.askyesno(
                "Module verwijderen",
                f"'{module['naam']}' en alle bijhorende taken verwijderen?",
        ):
            db.delete_module(module_id)
            refresh_modules()
            on_select(None)

    menu = tk.Menu(frame, tearoff=0)
    menu.add_command(label="Bewerken", command=edit_selected)
    menu.add_command(label="Verwijderen", command=delete_selected)

    def show_menu(event):
        index = list.nearest(event.y)
        bbox = list.bbox(index)

        if bbox is None or not (bbox[1] <= event.y <= bbox[1] + bbox[3]):
            return
        list.selection_clear(0, tk.END)
        list.selection_set(index)
        handle_select(None)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    list.bind("<Button-3>", show_menu)

    def refresh_modules(select_id=None):
        list.delete(0, tk.END)
        module_ids.clear()
        for module in db.get_modules():
            list.insert(tk.END, module["naam"])
            module_ids.append(module["id"])


    def handle_select(event):
        selection = list.curselection()
        if selection:
            on_select(module_ids[selection[0]])

    list.bind("<<ListboxSelect>>", handle_select)

    def open_module_form(module=None):
        form = tk.Toplevel(frame)
        form.title("Module bewerken" if module else "Nieuwe module")
        form.grab_set() # hoofdvenster blokkeren tot het form dicht is

        ttk.Label(form, text="Naam").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        name_entry = tk.Entry(form, width=20)
        name_entry.grid(row=0, column=1, padx=10, pady=5)

        ttk.Label(form, text="Omschrijving").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        description_entry = tk.Entry(form, width=20)
        description_entry.grid(row=1, column=1, padx=10, pady=5)

        if module:
            name_entry.insert(0, module["naam"])
            description_entry.insert(0, module["omschrijving"])

        def save():
            name = name_entry.get().strip()
            description = description_entry.get().strip()
            if not name:
                return
            if module:
                db.update_module(module["id"], name, description)
                refresh_modules(select_id=module["id"])
            else:
                db.create_module(name, description)
                refresh_modules()
            form.destroy()

        ttk.Button(form, text="Opslaan", command=save).grid(row=2, column=1, padx=10, pady=10, sticky="e")

        name_entry.focus_force() # cursor staat direct in het eerste veld (naam)

    refresh_modules()

    return frame






    return frame

