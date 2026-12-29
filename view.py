import mechanics
import tkinter as tk

venster = tk.Tk()
venster.attributes("-fullscreen", True)  # Zet het spel op volledig scherm
venster.bind(
    "<Escape>", lambda e: venster.destroy()
)  # Sluit spel af met Escape

h = venster.winfo_screenheight()  # Hoogte scherm
b = venster.winfo_screenwidth()  # Breedte scherm
canvas = tk.Canvas(
    venster, bg="#C67D42", highlightthickness=0
)  #  bruine tekenveld
canvas.pack(fill="both", expand=True)

canvas.create_rectangle(
    0, h - 80, b, h, fill="#5C3A21", outline=""
)  #  donkerbruine weg
strepen = [
    canvas.create_rectangle(
        x, h - 45, x + 80, h - 35, fill="white", outline="", tags="wereld"
    )
    for x in range(0, b + 200, 200)
]  # elke 200 pixels een witte wegstreep met tag 'wereld'

#auto
auto_x = 150  # Startpositie van links
auto_y = h - 80  # Hoogte op de weg

canvas.create_polygon(
    auto_x,
    auto_y - 18,
    auto_x + 5,
    auto_y - 45,
    auto_x + 25,
    auto_y - 72,
    auto_x + 85,
    auto_y - 72,
    auto_x + 110,
    auto_y - 48,
    auto_x + 150,
    auto_y - 42,
    auto_x + 152,
    auto_y - 18,
    fill="#6C8E9B",
    outline="#3A4E56",
    width=2,
    tags="auto",
)  # Carrosserie

ramen = [
    (28, -67, 55, -67, 55, -48, 18, -48, "#2F4F4F"),
    (62, -67, 82, -67, 102, -48, 62, -48, "#2F4F4F"),
]  # Coördinaten van de 2 ramen
for x1, y1, x2, y2, x3, y3, x4, y4, kleur in ramen:
  canvas.create_polygon(
      auto_x + x1,
      auto_y + y1,
      auto_x + x2,
      auto_y + y2,
      auto_x + x3,
      auto_y + y3,
      auto_x + x4,
      auto_y + y4,
      fill=kleur,
      outline="",
      tags="auto",
  )  #alle ramen

ovalen = [
    (45, -40, 70, -25, "#8B4513"),
    (115, -38, 135, -28, "#8B4513"),
    (18, -34, 52, 0, "#1E1E1E"),
    (27, -25, 43, -9, "#9E9E9E"),
    (102, -34, 136, 0, "#1E1E1E"),
    (111, -25, 127, -9, "#9E9E9E"),
]  # Coördinaten van roestplekken en wielen
for x1, y1, x2, y2, kleur in ovalen:
  canvas.create_oval(
      auto_x + x1,
      auto_y + y1,
      auto_x + x2,
      auto_y + y2,
      fill=kleur,
      outline="",
      tags="auto",
  )  # alle ovalen

blokken = [
    (148, -38, 154, -28, "#FFFACD"),
    (-4, -24, 8, -15, "#4A4A4A"),
    (145, -24, 156, -15, "#4A4A4A"),
]  # Coördinaten van koplamp en bumpers
for x1, y1, x2, y2, kleur in blokken:
  canvas.create_rectangle(
      auto_x + x1,
      auto_y + y1,
      auto_x + x2,
      auto_y + y2,
      fill=kleur,
      outline="",
      tags="auto",
  )  # koplamp en bumpers

# MOTOR AAN/UIT ZETTEN MET 'D'
engine_tekst = canvas.create_text(
    150, 80, text="", fill="white", font=("Arial", 24, "bold")
)  # Leeg tekstvak linksboven


def schakel_motor(event):
  mechanics.engine_on = (
      not mechanics.engine_on
  )  # Draait True om naar False (en andersom)
  tekst = (
      "ENGINE ON" if mechanics.engine_on else "ENGINE OFF"
  )  #  juiste tekst kiezen
  canvas.itemconfig(engine_tekst, text=tekst)  # nieuwe tekst op het scherm


venster.bind("<d>", schakel_motor)  # Koppel de 'd'-toets aan de functie


# GAME-LOOP (DRAAIT 60 KEER PER SECONDE)
def game_loop():
  global auto_x
  verschil = mechanics.update_auto()  # Haal op hoeveel pixels de auto beweegt
  auto_x += verschil  #  optellen bij de totaal afgelegde afstand

  if auto_x < 400:
    canvas.move(
        "auto", verschil, 0
    )  # Tot 400 pixels rijdt de auto zelf naar rechts
  else:
    canvas.move("wereld", -verschil, 0)  # Daarna schuift de wereld naar links

  for streep in strepen:
    if (
        canvas.coords(streep)[2] < 0
    ):  # Als een streep links helemaal uit beeld is:
      canvas.move(streep, b + 200, 0)  # Zet hem rechts weer terug in beeld

  venster.after(16, game_loop)  # Herhaalt functie na 16 milliseconden


game_loop()  # Start de game-loop op
venster.mainloop()  # Houd het spelvenster open



