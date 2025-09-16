import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime


class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("700x500")
        # Labels and Entries
        self.expense_name_label = tk.Label(root, text="Expense Name:")
        self.expense_name_label.pack(pady=5)
        self.expense_name_entry = tk.Entry(root,width=50)
        self.expense_name_entry.pack(pady=5)
        self.amount_label = tk.Label(root, text="Amount:")
        self.amount_label.pack(pady=5)
        self.amount_entry = tk.Entry(root,width=50)
        self.amount_entry.pack(pady=5)
        self.save_button = tk.Button(root, text="Save Expense", command=self.save_expenses)
        self.save_button.pack(pady=5)
        # Treeview for displaying expenses
        self.tree=ttk.Treeview(root,columns=("Name","Amount","Date"),show='headings')
        self.tree.pack(pady=20,fill=tk.BOTH,expand=True)
        self.tree.heading("Name",text="Expense Name")
        self.tree.heading("Amount",text="Amount")
        self.tree.heading("Date",text="Date")
        #delete button
        self.delete_btn=tk.Button(root,text="Delete Selected",command=self.delete_expense)
        self.delete_btn.pack(pady=5)
        #totale label
        self.total_label=tk.Label(root,text="Total Expenses: $0.00",font=("Arial",14))
        self.total_label.pack(pady=5)
        #improve ux with Enter key
        self.root.bind('<Return>', lambda event: self.save_expenses())
        #load existing expenses
        self.load_expenses()
    def update_total(self,expenses):
        Total=sum(float(expense["amount"]) for expense in expenses)
        self.total_label.config(text=f"Total Expenses: ${Total:.2f}")
    def delete_expense(self):
        Selected_item=self.tree.selection()
        if not Selected_item:
            messagebox.showerror("Selection Error","Please select an item to delete.")
            return
        self.tree.delete(Selected_item)
        # Also remove from JSON file
        expenses=[]
        for child in self.tree.get_children():
            item=self.tree.item(child)["values"]
            expenses.append({"name":item[0],"amount":item[1],"date":item[2]})
        with open("expenses.json","w") as file:
            json.dump(expenses,file,indent=4)   
        messagebox.showinfo("Success","Expense deleted successfully.")
    def load_expenses(self):
        
        if os.path.exists("expenses.json"):
            with open("expenses.json", "r") as file:
                expenses = json.load(file)
            for expense in expenses:
                self.tree.insert("", tk.END, values=(expense["name"], expense["amount"], expense["date"]))        
            self.update_total(expenses)
    def save_expenses(self):
        name = self.expense_name_entry.get()
        amount=self.amount_entry.get()
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if not name or not amount:
            messagebox.showerror("Input Error", "Please enter both expense name and amount.")
            return  
        try:
            amount = float(amount)
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid amount.")
            return
        expense = {"name": name, "amount": amount, "date": date}
        if os.path.exists("expenses.json"):
            with open("expenses.json", "r") as file:
                expenses = json.load(file)
        else:
            expenses = []
        expenses.append(expense)
        with open("expenses.json", "w") as file:
            json.dump(expenses, file, indent=4)
        self.expense_name_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        messagebox.showinfo("Success", "Expense saved successfully.")
        self.tree.insert("", tk.END, values=(name, amount, date))
        self.update_total(expenses)
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
