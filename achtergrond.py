import tkinter as tk
import random

BREEDTE = 800
HOOGTE = 600

class Achtergrond:
    def __init__(self, root):
        self.root = root
        self.root.title("Earn to Die - Achtergrond Test")
        self.root.resizable(False, False)

