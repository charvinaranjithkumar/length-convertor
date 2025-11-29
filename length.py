import tkinter as tk
from tkinter import messagebox

# ----------------- Create Main Window -----------------
root = tk.Tk()
root.title("✨ Neon Length Converter ✨")
root.geometry("450x350")
root.configure(bg="#0f0f0f")  # dark background for neon effect
root.resizable(False, False)

# ----------------- Fonts & Colors -----------------
label_font = ("Comic Sans MS", 14, "bold")
entry_font = ("Arial", 14)
button_font = ("Arial", 12, "bold")
neon_pink = "#FF00FF"
neon_blue = "#00FFFF"
neon_green = "#39FF14"
neon_yellow = "#FFFF33"

# ----------------- Function -----------------
def convert_length():
    try:
        inches = float(inch_entry.get())
        cm = round(inches * 2.54, 2)
        result_label.config(text=f"✨ {inches} in = {cm} cm ✨")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# ----------------- Widgets -----------------
title_label = tk.Label(root, text="🦄 Neon Length Converter 🦄", bg="#0f0f0f",
                       fg=neon_pink, font=("Comic Sans MS", 18, "bold"))
title_label.pack(pady=20)

# Entry frame
entry_frame = tk.Frame(root, bg="#0f0f0f")
entry_frame.pack(pady=10)

inch_label = tk.Label(entry_frame, text="Inches:", bg="#0f0f0f", fg=neon_blue, font=label_font)
inch_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")

inch_entry = tk.Entry(entry_frame, font=entry_font, bg="#1f1f1f", fg=neon_green, width=12, justify="center")
inch_entry.grid(row=0, column=1, pady=5)

# Convert button
convert_button = tk.Button(root, text="💫 Convert 💫", font=button_font,
                           bg="#FF00FF", fg="#0f0f0f", activebackground="#00FFFF",
                           activeforeground="#0f0f0f", relief="raised", bd=5, command=convert_length)
convert_button.pack(pady=20)

# Result label
result_label = tk.Label(root, text="", bg="#0f0f0f", fg=neon_yellow, font=("Comic Sans MS", 16, "bold"))
result_label.pack(pady=15)

# Neon border glow animation for button
def animate_button():
    current_color = convert_button.cget("bg")
    if current_color == "#FF00FF":
        convert_button.config(bg="#00FFFF")
    else:
        convert_button.config(bg="#FF00FF")
    root.after(500, animate_button)

animate_button()

# ----------------- Run Application -----------------
root.mainloop()
