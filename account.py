from tkinter import messagebox
from database import conn, cursor
from datetime import datetime


# Get the latest balance
def get_balance(user_id):

    cursor.execute(
        "SELECT balance FROM users WHERE id = ?",
        (user_id,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return 0


# Deposit money
def deposit_money(user_id, amount):

    if amount <= 0:
        messagebox.showerror(
            "Error",
            "Enter a valid amount"
        )
        return False


    cursor.execute(
        """
        UPDATE users
        SET balance = balance + ?
        WHERE id = ?
        """,
        (amount, user_id)
    )


    cursor.execute(
        """
        INSERT INTO transactions
        (user_id, transaction_type, amount, description, date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            "Deposit",
            amount,
            "Cash deposit",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )


    conn.commit()

    return True


# Withdraw money
def withdraw_money(user_id, amount):

    if amount <= 0:
        messagebox.showerror(
            "Error",
            "Enter a valid amount"
        )
        return False


    balance = get_balance(user_id)


    if amount > balance:

        messagebox.showerror(
            "Error",
            "Insufficient balance"
        )

        return False


    cursor.execute(
        """
        UPDATE users
        SET balance = balance - ?
        WHERE id = ?
        """,
        (amount, user_id)
    )


    cursor.execute(
        """
        INSERT INTO transactions
        (user_id, transaction_type, amount, description, date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            "Withdrawal",
            amount,
            "Cash withdrawal",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )


    conn.commit()

    return True