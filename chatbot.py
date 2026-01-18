import tkinter as tk
from tkinter import scrolledtext

# ------------------ CHATBOT LOGIC ------------------
def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi! 👋"
    elif user_input == "how are you":
        return "I'm fine, thanks! 😊"
    elif user_input == "bye":
        return "Goodbye! Have a nice day 👋"
    else:
        return "Sorry, I don't understand that."

# ------------------ SEND MESSAGE FUNCTION ------------------
def send_message():
    user_text = user_entry.get()

    if user_text.strip() == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + user_text + "\n")

    bot_reply = chatbot_response(user_text)
    chat_area.insert(tk.END, "Bot: " + bot_reply + "\n\n")

    chat_area.config(state=tk.DISABLED)
    user_entry.delete(0, tk.END)

    if user_text.lower() == "bye":
        window.after(1500, window.destroy)

# ------------------ ENTER KEY SUPPORT ------------------
def enter_key(event):
    send_message()

# ------------------ UI SETUP ------------------
window = tk.Tk()
window.title("Basic Chatbot")
window.geometry("500x500")
window.config(bg="#2c3e50")

# ------------------ TITLE ------------------
title_label = tk.Label(
    window,
    text="🤖 BASIC CHATBOT",
    font=("Arial", 20, "bold"),
    bg="#2c3e50",
    fg="white"
)
title_label.pack(pady=10)

# ------------------ CHAT DISPLAY ------------------
chat_area = scrolledtext.ScrolledText(
    window,
    width=55,
    height=18,
    font=("Arial", 10),
    state=tk.DISABLED,
    bg="#ecf0f1"
)
chat_area.pack(pady=10)

# ------------------ INPUT FIELD ------------------
user_entry = tk.Entry(
    window,
    font=("Arial", 12),
    width=35
)
user_entry.pack(side=tk.LEFT, padx=10, pady=10)
user_entry.bind("<Return>", enter_key)

# ------------------ SEND BUTTON ------------------
send_button = tk.Button(
    window,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#27ae60",
    fg="white",
    command=send_message
)
send_button.pack(side=tk.LEFT, padx=5)

# ------------------ START ------------------
window.mainloop()
