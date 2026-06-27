# ============================================
# Project Name : Language Translator
# Intern       : Mastan SK
# Internship   : CodeAlpha AI Internship
# Description  : Translate text between
#                multiple languages using
#                Google Translator API.
# ============================================

# Import required libraries
from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Dictionary of supported languages
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

# Function to translate text
def translate():
    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    output_text.delete("1.0", END)
    output_text.insert(END, translated)

# Function to clear text
def clear_text():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)

# Function to copy translated text# Function to swap source and target languages
def swap_languages():
    source = source_lang.get()
    target = target_lang.get()

    source_lang.set(target)
    target_lang.set(source)
    # Function to enable dark mode
def dark_mode():
    root.configure(bg="#1E1E1E")

    title_label.config(bg="#1E1E1E", fg="white")

    footer_label.config(bg="#1E1E1E", fg="lightgray")
def copy_text():
    translated = output_text.get("1.0", END)

    root.clipboard_clear()
    root.clipboard_append(translated)

    messagebox.showinfo("Success", "Translated text copied!")

# ----------------------------
# Main Window
# ----------------------------
root = Tk()

root.title("🌍 Language Translator")
root.geometry("700x650")
root.configure(bg="#EAF4FC")
root.resizable(False, False)

# ----------------------------
# Heading
# ----------------------------
title_label = Label(
    root,
    text="🌍 Language Translator",
    font=("Segoe UI",22,"bold"),
    fg="#0056b3",
    bg="#EAF4FC"
)

title_label.pack(pady=15)

# ----------------------------
# Source Language
# ----------------------------
Label(
    root,
    text="Source Language",
    font=("Segoe UI", 12, "bold"),
    bg="#EAF4FC"
).pack()

source_lang = ttk.Combobox(root, width=30, state="readonly")
source_lang["values"] = list(languages.keys())
source_lang.current(0)
source_lang.pack(pady=5)

# ----------------------------
# Target Language
# ----------------------------
Label(
    root,
    text="Target Language",
    font=("Segoe UI", 12, "bold"),
    bg="#EAF4FC"
).pack()

target_lang = ttk.Combobox(root, width=30, state="readonly")
target_lang["values"] = list(languages.keys())
target_lang.current(1)
target_lang.pack(pady=5)

# ----------------------------
# Input
# ----------------------------
Label(
    root,
    text="Enter Text",
    font=("Segoe UI", 12, "bold"),
    bg="#EAF4FC"
).pack(pady=5)

input_text = Text(
    root,
    height=6,
    width=35,
    font=("Segoe UI", 11),
    relief="solid",
    bd=2
)
input_text.pack()

# ----------------------------
# Buttons
# ----------------------------
button_frame = Frame(root, bg="#EAF4FC")
button_frame.pack(pady=15)
Button(
    button_frame,
    text="⇄ Swap",
    command=swap_languages,
    font=("Segoe UI", 11, "bold"),
    bg="#6c757d",
    fg="white",
    width=15,
    cursor="hand2"
).grid(row=0, column=3, padx=8)
Button(
    button_frame,
    text="🌍 Translate",
    command=translate,
    font=("Segoe UI", 11, "bold"),
    bg="#28a745",
    fg="white",
    width=15,
    cursor="hand2"
).grid(row=0, column=0, padx=8)

Button(
    button_frame,
    text="🗑 Clear",
    command=clear_text,
    font=("Segoe UI", 11, "bold"),
    bg="#dc3545",
    fg="white",
    width=15,
    cursor="hand2"
).grid(row=0, column=1, padx=8)

Button(
    button_frame,
    text="📋 Copy",
    command=copy_text,
    font=("Segoe UI", 11, "bold"),
    bg="#007bff",
    fg="white",
    width=15,
    cursor="hand2"
).grid(row=0, column=2, padx=8)
Button(
    button_frame,
    text="🌙 Dark Mode",
    command=dark_mode,
    bg="black",
    fg="white",
    font=("Segoe UI",11,"bold"),
    width=15,
    cursor="hand2"
).grid(row=0,column=4,padx=8)
# ----------------------------
# Output
# ----------------------------
Label(
    root,
    text="Translated Text",
    font=("Segoe UI", 12, "bold"),
    bg="#EAF4FC"
).pack(pady=5)

output_text = Text(
    root,
    height=6,
    width=65,
    font=("Segoe UI", 11),
    relief="solid",
    bd=2
)
output_text.pack()

# ----------------------------
# Footer
# ----------------------------
footer_label = Label(
    root,
    text="Developed by Mastan SK | CodeAlpha AI Internship",
    font=("Segoe UI",10,"italic"),
    fg="gray",
    bg="#EAF4FC"
)

footer_label.pack(pady=20)

# Run the application
root.mainloop()