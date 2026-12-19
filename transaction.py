from tkinter import messagebox
from database import conn, cursor
from datetime import datetime


# Transfer money between two accounts
def transfer_money(sender_id, receiver_account, amount):

    if amount <= 0:

        messagebox.showerror(
            "Error",
            "Enter a valid amount"
        )

        return False


    # Get sender's balance
    cursor.execute(
        "SELECT balance, account_number FROM users WHERE id = ?",
        (sender_id,)
    )

    sender = cursor.fetchone()


    if sender is None:
        return False


    sender_balance = sender[0]
    sender_account = sender[1]


    # Check balance
    if amount > sender_balance:

        messagebox.showerror(
            "Error",
            "Insufficient balance"
        )

        return False


    # Find receiver
    cursor.execute(
        """
        SELECT id, name
        FROM users
        WHERE account_number = ?
        """,
        (receiver_account,)
    )

    receiver = cursor.fetchone()


    if receiver is None:

        messagebox.showerror(
            "Error",
            "Receiver account not found"
        )

        return False


    receiver_id = receiver[0]
    receiver_name = receiver[1]


    # Prevent transferring to the same account
    if receiver_id == sender_id:

        messagebox.showerror(
            "Error",
            "You cannot transfer money to yourself"
        )

        return False


    # Remove money from sender
    cursor.execute(
        """
        UPDATE users
        SET balance = balance - ?
        WHERE id = ?
        """,
        (amount, sender_id)
    )


    # Add money to receiver
    cursor.execute(
        """
        UPDATE users
        SET balance = balance + ?
        WHERE id = ?
        """,
        (amount, receiver_id)
    )


    date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


    # Record sender transaction
    cursor.execute(
        """
        INSERT INTO transactions
        (user_id, transaction_type, amount, description, date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            sender_id,
            "Transfer Sent",
            amount,
            f"Transfer to {receiver_name} ({receiver_account})",
            date
        )
    )


    # Record receiver transaction
    cursor.execute(
        """
        INSERT INTO transactions
        (user_id, transaction_type, amount, description, date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            receiver_id,
            "Transfer Received",
            amount,
            f"Transfer from {sender_account}",
            date
        )
    )


    conn.commit()


    messagebox.showinfo(
        "Success",
        f"₦{amount:,.2f} transferred successfully"
    )


    return True


# Get transaction history
def get_transactions(user_id):

    cursor.execute(
        """
        SELECT transaction_type, amount, description, date
        FROM transactions
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (user_id,)
    )


    return cursor.fetchall()