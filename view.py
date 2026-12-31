import math
import mechanics
import tkinter as tk
import random

venster = tk.Tk()
venster.attributes("-fullscreen", True)  # Zet het spel op volledig scherm
venster.bind(
    "<Escape>", lambda e: venster.destroy()
)  # Sluit het spel af met Escape

h = venster.winfo_screenheight()  # Hoogte van scherm
b = venster.winfo_screenwidth()  # Breedte van scherm
canvas = tk.Canvas(
    venster, bg="#C67D42", highlightthickness=0
)  # Maakt het bruine achtergrond
canvas.pack(fill="both", expand=True)


bergen = []


links_x1 = 100
top_x1 = 400
top_y1 = h - 500
rechts_x1 = 600
berg1 = canvas.create_polygon(links_x1, h - 80, top_x1, top_y1, rechts_x1, h - 80, fill="#A8602D", outline="#1E1E1E", tags="bergen")
bergen.append(berg1)

links_x2 = 500
top_x2 = 800
top_y2 = h - 600
rechts_x2 = 900
berg2 = canvas.create_polygon(links_x2, h - 80, top_x2, top_y2, rechts_x2, h - 80, fill="#A8602D", outline="#1E1E1E", tags="bergen")
bergen.append(berg2)

links_x3 = 700
top_x3 = 1100
top_y3 = h - 300
rechts_x3 = 1500
berg3 = canvas.create_polygon(links_x3, h - 80, top_x3, top_y3, rechts_x3, h - 80, fill="#A8602D", outline="#1E1E1E", tags="bergen")
bergen.append(berg3)

links_x4 =1400
top_x4 = 1500
top_y4 = h - 450
rechts_x4 = 1700
berg4 = canvas.create_polygon(links_x4, h - 80, top_x4, top_y4, rechts_x4, h - 80, fill="#A8602D", outline="#1E1E1E", tags="bergen")
bergen.append(berg4)
#bergen


canvas.create_rectangle(
    0, h - 80, b, h, fill="#5C3A21", outline=""
)  # Tekent de donkerbruine weg
strepen = [
    canvas.create_rectangle(
        x, h - 45, x + 80, h - 35, fill="white", outline="", tags="wereld"
    )
    for x in range(0, b + 200, 200)
]  # Maakt elke 200 pixels een witte wegstreep met tag 'wereld'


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
  )  # elk raam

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

# snelheidsmeter
meter_x = 140  # Middelpunt van de meter
meter_y = 130
straal = 85

canvas.create_oval(
    meter_x - straal,
    meter_y - straal,
    meter_x + straal,
    meter_y + straal,
    fill="#262422",
    outline="#555555",
    width=6,
)  # Donkere wijzerplaat

for stap in range(0, 125, 10):  # Tekent streepjes van 0 tot 120
  hoek = math.radians(-210 + (stap / 120) * 240)
  x1 = meter_x + (straal - 8) * math.cos(hoek)
  y1 = meter_y + (straal - 8) * math.sin(hoek)
  x2 = meter_x + (straal - 16) * math.cos(hoek)
  y2 = meter_y + (straal - 16) * math.sin(hoek)
  canvas.create_line(x1, y1, x2, y2, fill="white", width=2)

  if stap % 20 == 0:  # Zet getallen bij 0, 20, 40, 60, 80, 100, 120
    tx = meter_x + (straal - 30) * math.cos(hoek)
    ty = meter_y + (straal - 30) * math.sin(hoek)
    canvas.create_text(
        tx, ty, text=str(stap), fill="white", font=("Arial", 10, "bold")
    )

wijzer = canvas.create_line(
    meter_x, meter_y, meter_x, meter_y, fill="red", width=4
)  # De rode naald
canvas.create_oval(
    meter_x - 10,
    meter_y - 10,
    meter_x + 10,
    meter_y + 10,
    fill="#777777",
    outline="#222222",
    width=2,
)  # Grijze middenkapje

# 4. motor aan en uit zetten met 'D'
engine_tekst = canvas.create_text(
    140, 250, text="", fill="white", font=("Arial", 20, "bold")
)  # Tekst onder de meter

def schakel_motor(event):
  mechanics.engine_on = not mechanics.engine_on  # Wissel tussen True en False
  tekst = "ENGINE ON" if mechanics.engine_on else "ENGINE OFF"
  canvas.itemconfig(engine_tekst, text=tekst)

venster.bind("<d>", schakel_motor)  # Koppel de 'd'-toets aan de functie

# game loop (60 Hz)
def game_loop():
  global auto_x
  verschil = mechanics.update_auto()  # Haalt op hoeveel pixels de auto beweegt
  auto_x += verschil  # Tel dat op bij de totaal afgelegde afstand

  if auto_x < 400:
    canvas.move(
        "auto", verschil, 0
    )  # Tot 400 pixels rijdt de auto zelf naar rechts
  else:
    canvas.move("wereld", -verschil, 0) # Daarna schuift de wereld naar links
    canvas.move("bergen", -verschil * 0.3, 0)

  for streep in strepen:
    if (
        canvas.coords(streep)[2] < 0
    ):  # Als een streep links helemaal uit beeld is:
      canvas.move(streep, b + 200, 0)  # Zet hem rechts weer terug in beeld
  for berg in bergen:
    # Controleer of de rechtervoet (index 4) van de berg links uit beeld is
    if canvas.coords(berg)[4] < 0: #[4] achter canvas.coords(berg): omdat een driehoek 3 hoekpunten heeft — links [0, 1], top [2, 3], rechts [4, 5] — kijkt [4] precies of de rechtervoet van de berg voorbij de linkerrand 0 is geschoven
      breedte = random.randint(300, 700)  # Kiest een nieuwe breedte (300-700 px)
      hoogte = random.randint(150, 450)  # Kiest een nieuwe hoogte (150-450 px)

      links_x = b  # Start precies aan de rechterrand van het scherm
      rechts_x = links_x + breedte  # Rechtervoet van de berg
      top_x = links_x + random.randint(
          100, breedte - 100
      )  # Top op een willekeurige plek
      top_y = (h - 80) - hoogte  # Hoogte van de top boven de weg

      # Verplaats en vervorm de berg in één keer met zijn nieuwe 3 hoekpunten
      canvas.coords(berg, links_x, h - 80, top_x, top_y, rechts_x, h - 80)


  # Als een berg helemaal uit beeld is gaat die hem terug zetten in beeld

  # Berekenen en verplaatsen van de rode wijzer
  hoek = math.radians(-210 + (mechanics.snelheid / 120) * 240)
  punt_x = meter_x + (straal - 35) * math.cos(hoek)
  punt_y = meter_y + (straal - 35) * math.sin(hoek)
  canvas.coords(wijzer, meter_x, meter_y, punt_x, punt_y)

  venster.after(10, game_loop)  # Herhaal deze functie na 16 milliseconden

game_loop()  # Start de game-loop op
venster.mainloop()  # Houd het spelvenster open




