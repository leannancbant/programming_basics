import tkinter as tk
from tkinter import ttk
import db

def display_dashboard(parent):
    frame = tk.Frame(parent)

    tabel = ttk.Treeview(frame, columns=("omschrijving", "deadline", "uren", "prioriteit", "status"), show="headings",)
    tabel.heading("omschrijving", text="Omschrijving")
    tabel.heading("deadline", text="Deadline")
    tabel.heading("uren", text="Uren")
    tabel.heading("prioriteit", text="Prioriteit")
    tabel.heading("status", text="Status")
    tabel.pack(fill="both", expand=True)

    def show_taken(modules_id):
        tabel.delete(*tabel.get_children()) # Treeview leegmaken, opnieuw halen uit de database, opnieuw tonen
        for taak in db.get_taken(modules_id):
            tabel.insert("", tk.END, values=(
                taak["omschrijving"],
                taak["deadline"],
                taak["geschatte_uren"],
                taak["prioriteit"],
                taak["status"]
            ))

    return frame, show_taken