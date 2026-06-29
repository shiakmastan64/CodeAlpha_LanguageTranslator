import customtkinter as ctk
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from PIL import Image
# ----------------- Load FAQ -----------------

with open("faq.json", "r") as file:
    data = json.load(file)

questions = [item["question"] for item in data]
answers = [item["answer"] for item in data]

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(questions)

# ----------------- Theme -----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ----------------- Window -----------------

app = ctk.CTk()
app.geometry("1400x800")
app.minsize(1200,700)
robot_image = ctk.CTkImage(
    light_image=Image.open("robot.png"),
    dark_image=Image.open("robot.png"),
    size=(120, 120)
)
# ----------------- Sidebar -----------------

sidebar = ctk.CTkFrame(
    app,
    width=280,
    corner_radius=0,
    fg_color="#141B2D"
)
sidebar.pack(side="left", fill="y")

robot = ctk.CTkLabel(
    sidebar,
    image=robot_image,
    text=""
)
robot.pack(pady=(20,10))

title = ctk.CTkLabel(
    sidebar,
    text="FAQ Chatbot",
    font=("Arial", 24, "bold")
)
title.pack()
desc = ctk.CTkLabel(
    sidebar,
    text="Ask me anything!",
    font=("Arial", 15)
)
desc.pack()

new_chat = ctk.CTkButton(
    sidebar,
    text="New Chat"
)
new_chat.pack(pady=20)

made = ctk.CTkLabel(
    sidebar,
    text="Made by Mastan ❤️",
    font=("Arial", 14)
)
made.pack(side="bottom", pady=20)

# ----------------- Send Function -----------------

def send_message():

    user = entry.get()

    if user == "":
        return

    # Show user message
    chat_box.insert("end", "You: " + user + "\n")

    # Find answer
    user_vector = vectorizer.transform([user])
    result = cosine_similarity(user_vector, vectors)
    index = result.argmax()

    # Show bot answer
    chat_box.insert("end", "Bot: " + answers[index] + "\n\n")

    # Scroll to bottom
    chat_box.see("end")

    # Clear input
    entry.delete(0, "end")

# ----------------- Right Side -----------------

chat_area = ctk.CTkFrame(
    app,
    fg_color="#0F172A"
)
chat_area.pack(side="right", fill="both", expand=True, padx=10, pady=10)

welcome = ctk.CTkLabel(
    chat_area,
    text="👋 Welcome!\nI'm your FAQ Chatbot",
    font=("Arial", 24, "bold")
)
welcome.pack(pady=20)

chat_box = ctk.CTkTextbox(
    chat_area,
    width=700,
    height=350
)
chat_box.pack(padx=20, pady=10)

chat_box.insert(
    "end",
    "🤖 Bot: Hello! Ask me anything.\n\n"
)

# ----------------- Input -----------------

input_frame = ctk.CTkFrame(chat_area)
input_frame.pack(fill="x", padx=20, pady=10)

entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Type your question..."
)
entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

send_btn = ctk.CTkButton(
    input_frame,
    text="Send",
    command=send_message
)
send_btn.pack(side="right", padx=10)

# Press Enter to send
entry.bind("<Return>", lambda event: send_message())

# ----------------- Run -----------------

app.mainloop()