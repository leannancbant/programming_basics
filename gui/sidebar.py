import os
import tkinter as tk
from tkinter import ttk

import db


def display_sidebar(parent, on_select):
    frame = tk.Frame(parent, bg="white", width=250)

    title_label = tk.Label(frame, text="Studieplanner", font=("Arial", 18, "bold"))
    title_label.pack(fill="x", padx=20, pady=10)

    # lijn
    ttk.Separator(frame, orient="horizontal").pack(fill="x")

    list = tk.Listbox(frame, exportselection=False, width=25, borderwidth=0, highlightthickness=0)
    list.pack(fill="both", expand=True)

    module_ids = []
    for module in db.get_modules():
        list.insert(tk.END, module["naam"])
        module_ids.append(module["id"])

    def handle_select(event):
        selection = list.curselection()
        if selection:
            on_select(module_ids[selection[0]])

    list.bind("<<ListboxSelect>>", handle_select)



    return frame

