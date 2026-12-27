import sqlite3
from datetime import date
import calendar
import matplotlib.pyplot as plt
import numpy as np

conn = sqlite3.connect("EXPENSES.db")
cur = conn.cursor()
cur.execute( '''CREATE TABLE if not exists EXPENSES (
    id INTEGER primary key,
    date TEXT,
    category TEXT,
    amount REAL,
    description TEXT
)''')

#Func add expense
def add_expense(category, amount, description):
    today = date.today().isoformat()

    cur.execute('''INSERT into EXPENSES (date, category, amount,description)
                values(?,?,?,?)''',
                (today,category,amount,description))
    conn.commit()

def delete_expense(expense_id):
    
    cur.execute('''DELETE FROM expenses WHERE id = ?''' , (expense_id,))
    conn.commit()

    if cur.rowcount == 0:
        print('No  expense matches that ID.')
    else:
        print('Expense deleted.')


def show_category_totals():
    cur.execute(''' SELECT Category, Sum(amount) from EXPENSES GROUP BY Category''')
    rows = cur.fetchall()

    if not rows:
        print("No expenses found yet.")
        return

    print("\nCATEGORY TOTALS")
    print("-" * 25)
    for category, total in rows:
        print(f"{category:<15} ${total:.2f}")
    

    #GRAPHING
    labels = [row[0] for row in rows]
    
    values = [row[1] for row in rows]

    largest_index = np.argmax(values)

    explode = [0] * len(values)
    explode[largest_index] = 0.2

    plt.figure()
    plt.pie(values, labels=labels, explode = explode, autopct='%1.1f%%')
    plt.title("Expenses by Category")
    plt.tight_layout()
    plt.legend(title = "Categories:")
    plt.show()


#func search expense
def view_expenses():
    cur.execute('''SELECT * from EXPENSES''')
    rows = cur.fetchall()
    if not rows:
        print("No expenses found yet.")
        return

    print("\nALL EXPENSES")
    print("-" * 60)
    for expense_id, day, category, amount, description in rows:
        print(f"{expense_id:<4} {day:<12} {category:<15} ${amount:>9.2f}  {description}")



#func to calculate expenses by month›
def monthly_expenses(year, month):
    pattern = f'{year}-{month:02d}%'
    cur.execute(''' SELECT Sum(amount) from EXPENSES WHERE date LIKE ? ''', (pattern,))
    result = cur.fetchone()
    total = result[0]
    if total is None:
        total = 0

    print("\nMONTHLY EXPENSES")
    print("-" * 25)
    print(f"Total for {calendar.month_name[month]} {year}: ${total:.2f}")


#Main program
while True:
    print("\nPersonal Budget Tracker")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show totals by category")
    print("4. Show monthly expenses")
    print("5. Delete an Expense")
    print("6. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        category = input("Category: ")
        amount = float(input("Amount: "))
        description = input("Description: ")
        add_expense(category, amount, description)

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        show_category_totals()

    elif choice == "4":
        while True:
            user_month = int(input("Enter a month from 1 to 12: "))
            if user_month < 1 or user_month > 12:
                print("Invalid Input. Enter a month from 1 to 12: ")
            else:
                monthly_expenses(date.today().year, user_month)
                break

    elif choice == "5":
        view_expenses()
        expense_id = int(input('ID to Delete: '))
        delete_expense(expense_id)



    elif choice == "6":
        print("Goodbye.")
        break

    else:
        print("Invalid option.")


#This is a Github test
