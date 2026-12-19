import tkinter as tk
from tkinter import messagebox

from account import get_balance, deposit_money, withdraw_money
from transaction import transfer_money, get_transactions


# Open customer dashboard
def open_dashboard(user):

    dashboard = tk.Toplevel()

    dashboard.title("Customer Dashboard")
    dashboard.geometry("600x600")


    user_id = user[0]
    name = user[1]
    account_number = user[4]


    # ================= WELCOME =================

    tk.Label(
        dashboard,
        text=f"Welcome, {name}",
        font=("Arial", 20)
    ).pack(pady=15)


    tk.Label(
        dashboard,
        text=f"Account Number: {account_number}",
        font=("Arial", 12)
    ).pack()


    # ================= BALANCE =================

    balance_label = tk.Label(
        dashboard,
        text="",
        font=("Arial", 16)
    )

    balance_label.pack(pady=15)


    def update_balance():

        balance = get_balance(user_id)

        balance_label.config(
            text=f"Balance: ₦{balance:,.2f}"
        )


    update_balance()


    # ================= AMOUNT =================

    tk.Label(
        dashboard,
        text="Amount"
    ).pack()


    amount_entry = tk.Entry(dashboard)

    amount_entry.pack(pady=5)


    # ================= DEPOSIT =================

    def deposit():

        try:

            amount = float(amount_entry.get())

            if deposit_money(user_id, amount):

                update_balance()

                amount_entry.delete(0, tk.END)

                messagebox.showinfo(
                    "Success",
                    "Deposit successful"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter a valid number"
            )


    tk.Button(
        dashboard,
        text="Deposit",
        width=20,
        command=deposit
    ).pack(pady=5)


    # ================= WITHDRAW =================

    def withdraw():

        try:

            amount = float(amount_entry.get())

            if withdraw_money(user_id, amount):

                update_balance()

                amount_entry.delete(0, tk.END)

                messagebox.showinfo(
                    "Success",
                    "Withdrawal successful"
                )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter a valid number"
            )


    tk.Button(
        dashboard,
        text="Withdraw",
        width=20,
        command=withdraw
    ).pack(pady=5)


    # ================= TRANSFER =================

    tk.Label(
        dashboard,
        text="Receiver Account Number"
    ).pack(pady=(20, 5))


    receiver_entry = tk.Entry(dashboard)

    receiver_entry.pack()


    def transfer():

        try:

            amount = float(amount_entry.get())

            receiver_account = receiver_entry.get()


            if receiver_account == "":
                messagebox.showerror(
                    "Error",
                    "Enter receiver account number"
                )
                return


            if transfer_money(
                user_id,
                receiver_account,
                amount
            ):

                update_balance()

                amount_entry.delete(0, tk.END)
                receiver_entry.delete(0, tk.END)

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter a valid amount"
            )


    tk.Button(
        dashboard,
        text="Transfer Money",
        width=20,
        command=transfer
    ).pack(pady=5)


    # ================= TRANSACTION HISTORY =================

    def show_transactions():

        history_window = tk.Toplevel(dashboard)

        history_window.title("Transaction History")
        history_window.geometry("600x400")


        tk.Label(
            history_window,
            text="TRANSACTION HISTORY",
            font=("Arial", 18)
        ).pack(pady=15)