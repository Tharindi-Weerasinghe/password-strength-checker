import re
import tkinter as tk
from tkinter import messagebox
def check_password_strength(password):
    length_error=len(password)<8 
    
    digit_error=re.search(r"\d",password) is None
    uppercase_error=re.search(r"[A-Z]",password) is None
    lowercase_error=re.search(r"[a-z]",password) is None
    symbol_error=re.search(r"[@#$%&*!?]",password) is None

    errors = [length_error,digit_error,uppercase_error,lowercase_error,symbol_error]

    score = 5-sum(errors)

    if score == 5:
        return "Very Strong", "green"
    elif score == 4:
        return "Strong", "blue"
    elif score == 3:
        return "Medium", "orange"
    elif score == 2:
        return "Weak", "red"
    else:
        return "Very Weak", "red"

def check():
    password = entry.get()
    if not password:
        messagebox.showwarning("Warning", "Please enter a password!")
        return
    
    strength, color = check_password_strength(password)
    result_label.config(text=f"Strength: {strength}", fg=color)

# ---- GUI Window ----
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("350x200")
window.config(bg="#F0F0F0")

title_label = tk.Label(window, text="Enter Password:", font=("Arial", 12), bg="#F0F0F0")
title_label.pack(pady=10)

entry = tk.Entry(window, width=30, show="*")
entry.pack()

check_button = tk.Button(window, text="Check Strength", command=check)
check_button.pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 14), bg="#F0F0F0")
result_label.pack(pady=10)

window.mainloop()