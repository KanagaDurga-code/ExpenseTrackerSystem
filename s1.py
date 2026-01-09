from datetime import date

FILENAME = "expenses.txt"


def show_menu():
    print("\n====== EXPENSE TRACKER ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expense")
    print("4. Exit")


def add_expense():
    expense_date = date.today()
    category = input("Enter category (Food/Travel/Bills/etc): ")
    
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    description = input("Enter description: ")

    with open(FILENAME, "a") as file:
        file.write(f"{expense_date},{category},{amount},{description}\n")

    print("✅ Expense added successfully!")


def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            print("\nDate       | Category | Amount | Description")
            print("--------------------------------------------")
            for line in file:
                date_, category, amount, desc = line.strip().split(",")
                print(f"{date_} | {category} | {amount} | {desc}")
    except FileNotFoundError:
        print("⚠ No expenses found.")


def total_expense():
    total = 0
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                total += float(line.strip().split(",")[2])
        print(f"\n💰 Total Expense: ₹{total}")
    except FileNotFoundError:
        print("⚠ No expenses found.")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("👋 Exiting Expense Tracker. Thank you!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
