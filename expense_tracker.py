from datetime import datetime

expenses = []


# Load existing expenses
try:
    with open("expenses.txt", "r") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) == 3:
                amount, category, date = parts

                expenses.append({
                    "amount": float(amount),
                    "category": category,
                    "date": date
                })

except FileNotFoundError:
    pass


print("========================================")
print("          EXPENSE TRACKER")
print("========================================")


while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")
    print("5. Category Summary")
    print("6. Delete Expense")

    choice = input("\nEnter your choice: ")


    # ==============================
    # ADD EXPENSE
    # ==============================

    if choice == "1":

        try:
            amount = float(input("Enter expense amount: ₹"))

            if amount <= 0:
                print("\nAmount must be greater than zero.")
                continue

            category = input("Enter expense category: ").strip()

            if category == "":
                print("\nCategory cannot be empty.")
                continue

            date = datetime.now().strftime("%d-%m-%Y")

            expense = {
                "amount": amount,
                "category": category,
                "date": date
            }

            expenses.append(expense)

            # Save expense to file
            with open("expenses.txt", "a") as file:
                file.write(f"{amount}|{category}|{date}\n")

            print("\nExpense added successfully! ✅")
            print("Date:", date)


        except ValueError:
            print("\nPlease enter a valid amount!")


    # ==============================
    # VIEW EXPENSES
    # ==============================

    elif choice == "2":

        if len(expenses) == 0:
            print("\nNo expenses added yet.")

        else:

            print("\n========== EXPENSES ==========")

            for i, expense in enumerate(expenses, start=1):

                print(
                    f"{i}. ₹{expense['amount']:.2f} - "
                    f"{expense['category']} - "
                    f"{expense['date']}"
                )


    # ==============================
    # TOTAL EXPENSES
    # ==============================

    elif choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print(f"\nTotal Expenses: ₹{total:.2f}")


    # ==============================
    # EXIT
    # ==============================

    elif choice == "4":

        print("\nThank you for using Expense Tracker! 👋")
        break


    # ==============================
    # CATEGORY SUMMARY
    # ==============================

    elif choice == "5":

        if len(expenses) == 0:

            print("\nNo expenses available.")

        else:

            category_totals = {}

            for expense in expenses:

                category = expense["category"]
                amount = expense["amount"]

                if category in category_totals:
                    category_totals[category] += amount
                else:
                    category_totals[category] = amount

            print("\n====== CATEGORY SUMMARY ======")

            for category, total in category_totals.items():

                print(f"{category}: ₹{total:.2f}")


    # ==============================
    # DELETE EXPENSE
    # ==============================

    elif choice == "6":

        if len(expenses) == 0:

            print("\nNo expenses available to delete.")

        else:

            print("\n========== EXPENSES ==========")

            for i, expense in enumerate(expenses, start=1):

                print(
                    f"{i}. ₹{expense['amount']:.2f} - "
                    f"{expense['category']} - "
                    f"{expense['date']}"
                )

            try:

                number = int(
                    input("\nEnter expense number to delete: ")
                )

                if 1 <= number <= len(expenses):

                    deleted_expense = expenses.pop(number - 1)

                    # Rewrite the file with remaining expenses
                    with open("expenses.txt", "w") as file:

                        for expense in expenses:

                            file.write(
                                f"{expense['amount']}|"
                                f"{expense['category']}|"
                                f"{expense['date']}\n"
                            )

                    print("\nExpense deleted successfully! ✅")

                    print(
                        f"Deleted: ₹{deleted_expense['amount']:.2f} - "
                        f"{deleted_expense['category']}"
                    )

                else:

                    print("\nInvalid expense number!")

            except ValueError:

                print("\nPlease enter a valid number!")


    # ==============================
    # INVALID CHOICE
    # ==============================

    else:

        print("\nInvalid choice! Please try again.")