import tkinter as tk

def send_message():
    user_msg = entry.get()
    if user_msg.strip():
        chat_box.insert(tk.END, f"You: {user_msg}\n")
        entry.delete(0, tk.END)
        if "hello" in user_msg.lower():
            bot_msg = "Hello!"
        elif "how are you" in user_msg.lower():
            bot_msg = "I'm good, thanks!"
        else:
            bot_msg = "I didn't understand that."
        chat_box.insert(tk.END, f"Bot: {bot_msg}\n")

root = tk.Tk()
root.title("Simple Chat")

chat_box = tk.Text(root, height=20, width=50)
chat_box.pack(padx=10, pady=10)

entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=10, pady=10)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(side=tk.LEFT, pady=10)

root.mainloop()






    