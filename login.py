import tkinter as tk
from tkinter import messagebox
from database import conn, cursor
import random


# Generate a simple account number
def generate_account_number():

    while True:

        account_number = str(random.randint(1000000000, 9999999999))

        cursor.execute(
            "SELECT id FROM users WHERE account_number = ?",
            (account_number,)
        )

        existing_account = cursor.fetchone()

        if existing_account is None:
            return account_number


# Register a new user
def register_user(login):

    name = name_entry.get()
    username = username_entry.get()
    password = password_entry.get()


    if name == "" or username == "" or password == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields"
        )
        return


    account_number = generate_account_number()


    try:

        cursor.execute(
            """
            INSERT INTO users
            (name, username, password, account_number)
            VALUES (?, ?, ?, ?)
            """,
            (name, username, password, account_number)
        )

        conn.commit()


        messagebox.showinfo(
            "Account Created",
            f"Account created successfully!\n\n"
            f"Your account number is:\n{account_number}"
        )


        name_entry.delete(0, tk.END)
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)


    except Exception as error:

        messagebox.showerror(
            "Error",
            f"Registration failed: {error}"
        )


# Login user
def login_user(login):

    username = username_entry.get()
    password = password_entry.get()


    if username == "" or password == "":
        messagebox.showerror(
            "Error",
            "Please enter username and password"
        )
        return


    cursor.execute(
        """
        SELECT * FROM users
        WHERE username = ? AND password = ?
        """,
        (username, password)
    )


    user = cursor.fetchone()


    if user:

        messagebox.showinfo(
            "Success",
            "Login successful"
        )

        login.destroy()

        from dashboard import open_dashboard
        open_dashboard(user)

    else:

        messagebox.showerror(
            "Error",
            "Invalid username or password"
        )


# Create login/register window
def login_window(parent):

    global name_entry
    global username_entry
    global password_entry


    login = tk.Toplevel(parent)

    login.title("Login / Register")
    login.geometry("400x450")


    # Heading
    tk.Label(
        login,
        text="BANKING SYSTEM",
        font=("Arial", 20)
    ).pack(pady=20)


    # Name
    tk.Label(
        login,
        text="Name"
    ).pack()

    name_entry = tk.Entry(login)
    name_entry.pack()


    # Username
    tk.Label(
        login,
        text="Username"
    ).pack()

    username_entry = tk.Entry(login)
    username_entry.pack()


    # Password
    tk.Label(
        login,
        text="Password"
    ).pack()

    password_entry = tk.Entry(
        login,
        show="*"
    )

    password_entry.pack()


    # Register button
    tk.Button(
        login,
        text="Register",
        width=15,
        command=lambda: register_user(login)
    ).pack(pady=15)


    # Login button
    tk.Button(
        login,
        text="Login",
        width=15,
        command=lambda: login_user(login)
    ).pack()