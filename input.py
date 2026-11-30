expenses = []


def add_expense():
    try:
        amount = float(input("Enter amount: Rs. "))
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
    except ValueError as err:
        print("Invalid amount:", err)
        return

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if category == "":
        category = "General"
    if description == "":
        description = "No description"

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
    }
    expenses.append(expense)
    print("Expense added successfully!")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded.")
        return

    print("\n--- All Expenses ---")
    for i in range(len(expenses)):
        item = expenses[i]
        print(
            str(i + 1)
            + ". "
            + item["category"]
            + " - "
            + item["description"]
            + " - Rs. "
            + str(item["amount"])
        )


def search_by_category():
    if len(expenses) == 0:
        print("No expenses recorded to search.")
        return

    search_cat = input("Enter category to search: ").strip().lower()
    found = False

    for item in expenses:
        if item["category"].lower() == search_cat:
            print(item["category"], "-", item["description"], "- Rs.", item["amount"])
            found = True

    if not found:
        print("No expenses found in this category.")


def delete_expense():
    if len(expenses) == 0:
        print("No expenses to delete.")
        return

    view_expenses()
    try:
        num = int(input("Enter expense number to delete: "))
        removed = expenses.pop(num - 1)
        print("Deleted:", removed["description"], "- Rs.", removed["amount"])
    except ValueError:
        print("Please enter a valid number.")
    except IndexError:
        print("Expense number out of range.")


def show_summary():
    total = 0
    for item in expenses:
        total = total + item["amount"]

    print("Total expenses: Rs.", total)

    try:
        average = total / len(expenses)
        print("Average expense: Rs.", round(average, 2))
    except ZeroDivisionError:
        print("Average expense: Rs. 0 (no expenses yet)")


while True:
    try:
        print("\n1. Add Expense       2. View Expenses")
        print("3. Search Category   4. Delete Expense")
        print("5. Show Summary      6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            print("Thank you for using the tracker!")
            break
        else:
            print("Invalid choice. Try again.")
    except KeyboardInterrupt:
        print("\nProgram interrupted. Exiting safely.")
        break