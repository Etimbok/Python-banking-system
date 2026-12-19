import tkinter as tk
from login import login_window


# Create the main application window
root = tk.Tk()

root.title("Banking System")
root.geometry("500x400")


# Main heading
title_label = tk.Label(
    root,
    text="WELCOME TO BANKING SYSTEM",
    font=("Arial", 18)
)

title_label.pack(pady=50)


# Login button
login_button = tk.Button(
    root,
    text="Login / Register",
    width=20,
    command=lambda: login_window(root)
)

login_button.pack(pady=10)


# Exit button
exit_button = tk.Button(
    root,
    text="Exit",
    width=20,
    command=root.destroy
)

exit_button.pack(pady=10)


# Keep the application running
root.mainloop()