import pygame
from PIL import Image, ImageTk
import tkinter as tk
window = tk.Tk()
window.geometry("600x400")
window.title("MP3 Player")

pygame.mixer.init()

img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)

def click():
    button = tk.Frame(window)
    button.pack(pady=10)

    tk.Button(button, text="Play", command=play).pack(side="left", padx=5)
    tk.Button(button, text="Pause", command=pause).pack(side="left", padx=5)

def limbo_click():
    pygame.mixer.music.load("Limbo.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(100)

    img = Image.open("limboimage.jpg")
    img = img.resize((400, 250))
    pic = ImageTk.PhotoImage(img)
    img_store = tk.Label(window, image=pic, bg="white")
    img_store.pack(fill="both", expand="True")
    img_store.image = pic

    limbobutton = tk.Frame(window)
    limbobutton.pack(pady=10)

    tk.Button(limbobutton, text="Play", command=play).pack(side="left", padx=5)
    tk.Button(limbobutton, text="Pause", command=pause).pack(side="left", padx=5)

def jumper_click():
    pygame.mixer.music.load("jumper.mp3")
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(100)

    img = Image.open("Jumper.webp")
    img = img.resize((400, 250))
    pic = ImageTk.PhotoImage(img)
    img_store = tk.Label(window, image=pic, bg="white")
    img_store.pack(fill="both", expand="True")
    img_store.image = pic

    img_store.image = pic

def play():
    pygame.mixer.music.unpause()
def pause():
    pygame.mixer.music.pause()

songlist = tk.Frame(window)
songlist.pack(pady=10)

tk.Button(songlist, text="Limbo - Geometry Dash", command=limbo_click).pack(side="left", padx=5)
tk.Button(songlist, text="Jumper - Geometry Dash", command=jumper_click).pack(side="left", padx=5)

tk.Label(window, bg="white")

window.mainloop()