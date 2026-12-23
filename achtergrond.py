import tkinter as tk

venster = tk.Tk()
venster.attributes("-fullscreen", True)
venster.bind("<Escape>", lambda e: venster.destroy())

canvas = tk.Canvas(venster, bg="#C67D42", highlightthickness=0)
canvas.pack(fill="both", expand=True)

venster.mainloop()
