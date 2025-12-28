# Expense Tracker Project
# First Year Mini Project

def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")


def add_expense():
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food, Travel, etc.): ")
        date = input("Enter date (DD-MM-YYYY): ")

        with open("expenses.txt", "a") as file:
            file.write(f"{date},{category},{amount}\n")

        print("✅ Expense added successfully!")

    except ValueError:
        print("❌ Invalid amount! Please enter numbers only.")


def view_expenses():
    print("\nDate\t\tCategory\tAmount")
    print("--------------------------------------")

    try:
        with open("expenses.txt", "r") as file:
            empty = True
            for line in file:
                empty = False
                date, category, amount = line.strip().split(",")
                print(f"{date}\t{category}\t\t{amount}")

            if empty:
                print("No expenses recorded yet.")

    except FileNotFoundError:
        print("No expenses found.")


def show_total():
    total = 0

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                _, _, amount = line.strip().split(",")
                total += float(amount)

        print(f"\n💰 Total Expense: {total}")

    except FileNotFoundError:
        print("No expenses found.")


# -------- MAIN PROGRAM --------
while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("\nThank you for using Expense Tracker!")
        break
    else:
        print("❌ Invalid choice! Please select 1-4.")
