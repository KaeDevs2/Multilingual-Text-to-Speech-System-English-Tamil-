import tkinter as tk
from tkinter import messagebox
from gtts import gTTS
from googletrans import Translator
import pygame
import time
import os

translator = Translator()
pygame.mixer.init()

def speak_text():
    text = text_entry.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    lang_choice = lang_var.get()
    try:
        if lang_choice == "English":
            tts = gTTS(text=text, lang='en')
            filename_prefix = "english"
        elif lang_choice == "Tamil":
            tts = gTTS(text=text, lang='ta')
            filename_prefix = "tamil"
        elif lang_choice == "English → Tamil":
            translated = translator.translate(text, dest='ta')
            tts = gTTS(text=translated.text, lang='ta')
            translation_label.config(text=f"Translated Text:\n{translated.text}")
            filename_prefix = "eng_to_tam"
        elif lang_choice == "Tamil → English":
            translated = translator.translate(text, dest='en')
            tts = gTTS(text=translated.text, lang='en')
            translation_label.config(text=f"Translated Text:\n{translated.text}")
            filename_prefix = "tam_to_eng"

        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{filename_prefix}_{timestamp}.mp3"

        tts.save(filename)
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            root.update()
            time.sleep(0.1)

        messagebox.showinfo("Saved", f"Audio saved as: {filename}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

root = tk.Tk()
root.title("Multilingual Text-to-Speech System (English–Tamil)")
root.geometry("600x400")
root.resizable(False, False)
root.configure(bg="#f8f9fa")

title_label = tk.Label(root, text="🗣️ Multilingual Text-to-Speech (English–Tamil)",
                       font=("Arial", 16, "bold"), bg="#f8f9fa", fg="#007bff")
title_label.pack(pady=10)

text_entry = tk.Text(root, wrap="word", width=60, height=7, font=("Arial", 12))
text_entry.pack(pady=10)

lang_var = tk.StringVar(value="English → Tamil")
lang_menu = tk.OptionMenu(root, lang_var, "English", "Tamil", "English → Tamil", "Tamil → English")
lang_menu.config(font=("Arial", 11))
lang_menu.pack(pady=5)

speak_button = tk.Button(root, text="🔊 Speak", font=("Arial", 13, "bold"),
                         bg="#28a745", fg="white", padx=15, pady=5, command=speak_text)
speak_button.pack(pady=10)

translation_label = tk.Label(root, text="", font=("Arial", 11), bg="#f8f9fa", fg="#343a40", wraplength=550, justify="left")
translation_label.pack(pady=10)

footer_label = tk.Label(root, text="Developed in Python using gTTS & Google Translate API",
                        font=("Arial", 9, "italic"), bg="#f8f9fa", fg="#6c757d")
footer_label.pack(side="bottom", pady=5)

root.mainloop()
