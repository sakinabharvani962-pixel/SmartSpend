
# ==========================================
# SMARTSPEND
# Student Expense and Budget Manager
# ==========================================

# Initial variables and lists
budget = 0.0
expenses = []

# Function for input validation
def get_amount(message):
    while True:
        try:
            amount = float(input(message))

            if 0 < amount < float("inf"):
                return amount
            else:
                print("Please enter a valid positive amount.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# Function to calculate total expenses
def calculate_total(expenses):
    total = 0.0

    for expense in expenses:
        total += expense["amount"]

    return total


# Welcome screen
print("========================================")
print("         WELCOME TO SMARTSPEND")
print("    Student Expense & Budget Manager")
print("========================================")

student_name = input("Enter your name: ")

print(f"\nWelcome, {student_name}!")
print("Manage your expenses and budget easily.")


# Main menu loop
while True:

    print("\n========================================")
    print("            SMARTSPEND MENU")
    print("========================================")
    print("1. Set Monthly Budget")
    print("2. Add Expense")
    print("3. View Expenses")
    print("4. View Budget Summary")
    print("5. Exit")
    print("========================================")

    choice = input("Enter your choice: ").strip()


    # OPTION 1: Set monthly budget
    if choice == "1":

        budget = get_amount("Enter monthly budget: $")

        print("\nBudget successfully set!")
        print(f"Monthly budget: ${budget:.2f}")


    # OPTION 2: Add an expense
    elif choice == "2":

        if budget == 0:
            print("Please set your monthly budget first.")
            continue

        description = input("Enter expense description: ").strip()

        while description == "":
            print("Description cannot be empty.")
            description = input("Enter expense description: ").strip()

        categories = [
            "Food",
            "Transport",
            "School Supplies",
            "Entertainment",
            "Other"
        ]

        print("\n========================================")
        print("          EXPENSE CATEGORIES")
        print("========================================")

        for number, category in enumerate(categories, 1):
            print(f"{number}. {category}")

        while True:

            category_choice = input("Select category: ")

            if category_choice in ["1", "2", "3", "4", "5"]:
                category = categories[int(category_choice) - 1]
                break

            else:
                print("Invalid category. Please try again.")

        amount = get_amount("Enter expense amount: $")

        expenses.append({
            "description": description,
            "category": category,
            "amount": amount
        })

        print("\nExpense recorded successfully!")
        print(f"Description: {description}")
        print(f"Category: {category}")
        print(f"Amount: ${amount:.2f}")


    # OPTION 3: View recorded expenses
    elif choice == "3":

        print("\n========================================")
        print("            EXPENSE RECORDS")
        print("========================================")

        if len(expenses) == 0:
            print("No expenses recorded yet.")

        else:

            for number, expense in enumerate(expenses, 1):

                print(f"Expense {number}")
                print(f"Description: {expense['description']}")
                print(f"Category: {expense['category']}")
                print(f"Amount: ${expense['amount']:.2f}")
                print("----------------------------------------")

            total = calculate_total(expenses)

            print(f"Number of expenses: {len(expenses)}")
            print(f"Total expenses: ${total:.2f}")

        print("========================================")


    # OPTION 4: View budget summary
    elif choice == "4":

        if budget == 0:
            print("Please set your monthly budget first.")
            continue

        total = calculate_total(expenses)
        remaining_budget = budget - total
        percentage = (total / budget) * 100

        print("\n========================================")
        print("             BUDGET SUMMARY")
        print("========================================")

        print(f"Student Name: {student_name}")
        print(f"Monthly Budget: ${budget:.2f}")
        print(f"Total Expenses: ${total:.2f}")
        print(f"Remaining Budget: ${remaining_budget:.2f}")
        print(f"Budget Used: {percentage:.1f}%")
        print(f"Recorded Expenses: {len(expenses)}")

        print("----------------------------------------")

        # Expense breakdown by category
        print("EXPENSE BREAKDOWN")

        categories = [
            "Food",
            "Transport",
            "School Supplies",
            "Entertainment",
            "Other"
        ]

        for category in categories:

            category_total = 0.0

            for expense in expenses:

                if expense["category"] == category:
                    category_total += expense["amount"]

            print(f"{category}: ${category_total:.2f}")

        print("----------------------------------------")

        # Budget status and warnings
        if remaining_budget < 0:

            print("STATUS: BUDGET EXCEEDED")
            print("WARNING: You have exceeded your budget!")
            print(f"Overspent by: ${abs(remaining_budget):.2f}")

        elif remaining_budget <= budget * 0.20:

            print("STATUS: LOW BUDGET")
            print("WARNING: Your remaining budget is low!")

        else:

            print("STATUS: WITHIN BUDGET")
            print("Great! You are managing your budget well.")

        print("========================================")


    # OPTION 5: Exit program
    elif choice == "5":

        print("\n========================================")
        print("     THANK YOU FOR USING SMARTSPEND")
        print("========================================")

        print(f"Have a great day, {student_name}!")
        print("Spend wisely and save responsibly.")

        print("========================================")

        break


    # Invalid menu selection
    else:

        print("Invalid choice. Please select a number from 1 to 5.")