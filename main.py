import tkinter as tk
import db

from gui.sidebar import display_sidebar
from gui.dashboard import display_dashboard

def main():
    db.create_tables()

    window = tk.Tk()
    window.geometry(f"{window.winfo_screenmmwidth()}x{window.winfo_screenmmheight()}")
    window.title("Studieplanner")

    window.columnconfigure(0, weight=0)
    window.columnconfigure(1, weight=1)
    window.rowconfigure(0, weight=1)

    container, show_taken = display_dashboard(window)
    container.grid(row=0, column=1, sticky="nsew")

    sidebar = display_sidebar(window, show_taken)
    sidebar.grid(row=0, column=0, sticky="nsw")


    window.mainloop()

if __name__ == '__main__':
    main()
