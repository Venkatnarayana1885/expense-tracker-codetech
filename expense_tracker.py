import csv
import os

FILE_NAME = "expenses.csv"

def add_expense():
    name = input("Enter Expense Name: ")
    amount = input("Enter Amount: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, amount])

    print("Expense Added Successfully!")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(f"Expense: {row[0]}, Amount: ₹{row[1]}")
            total += float(row[1])

    print(f"\nTotal Expenses: ₹{total}")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid Choice!")