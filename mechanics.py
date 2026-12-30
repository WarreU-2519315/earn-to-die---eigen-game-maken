engine_on = False  #  motor aan of uit
snelheid = 0.0  # snelheid in km/u


def update_auto():
  global snelheid  # toestemming om 'snelheid' buiten deze functie aan te passen
  if engine_on:
    snelheid = min(120.0, snelheid + 0.4)  # Versnel met 0.2, tot maximaal 50.0
  else:
    snelheid = max(0.0, snelheid - 0.5)  # Rem af met 0.5, tot minimaal 0.0
  return snelheid * 0.1  # Geeft terug hoeveel pixels de auto dit frame beweegt



