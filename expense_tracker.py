expenses = []

while True:

    print("\n🔹 🔹 🔹 🔹 🔹 🔹 🔹 🔹 🔹 🔹")
    print("     PERSONAL EXPENSE TRACKER")
    print("🔹 🔹 🔹 🔹 🔹 🔹 🔹 🔹 🔹 🔹")

    print("\n💗 Welcome to your Expense Tracker 💗")
    print("Manage your money. Track your expenses.")

    print("\n📌 MAIN MENU")
    print("1. 💳 Add New Expense")
    print("2. 🧾 View Expense History")
    print("3. 💰 Calculate Total Expenses")
    print("4. 📊 Category-wise Analysis")
    print("5. 📅 Monthly Expense Report")
    print("6. 🚪 Exit")

    choice = input("\n🔹 Enter your choice: ")

    if choice == "1":

        print("\n💳 ADD NEW EXPENSE")

        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        date = input("Enter date (DD/MM/YYYY): ")
        description = input("Enter description: ")

        expense = {
            "amount": amount,
            "category": category,
            "date": date,
            "description": description
        }

        expenses.append(expense)

        print("\n💾 Expense saved successfully!")

    elif choice == "2":

        print("\n🧾 EXPENSE HISTORY")

        if len(expenses) == 0:
            print("No expenses found!")

        else:
            for expense in expenses:
                print("\n------------------------")
                print("Amount: ₹", expense["amount"])
                print("Category:", expense["category"])
                print("Date:", expense["date"])
                print("Description:", expense["description"])

            print("\n✅ End of Expense History")

    elif choice == "3":

        print("\n💰 TOTAL EXPENSES")

        total = 0

        for expense in expenses:
            total = total + expense["amount"]

        print("Your Total Expenses: ₹", total)

    elif choice == "4":

        print("\n📊 CATEGORY-WISE ANALYSIS")

        if len(expenses) == 0:
            print("No expenses found!")

        else:
            categories = {}

            for expense in expenses:
                category = expense["category"]
                amount = expense["amount"]

                if category in categories:
                    categories[category] += amount
                else:
                    categories[category] = amount

            for category, total in categories.items():
                print(category, ":", "₹", total)

    elif choice == "5":

        print("\n📅 MONTHLY EXPENSE REPORT")

        month = input("Enter month (MM): ")
        year = input("Enter year (YYYY): ")

        monthly_total = 0

        for expense in expenses:
            date = expense["date"]

            expense_month = date[3:5]
            expense_year = date[6:10]

            if expense_month == month and expense_year == year:
                monthly_total += expense["amount"]

        print("\nYour Monthly Expenses: ₹", monthly_total)

    elif choice == "6":

        print("\n💗 Thank you for using Personal Expense Tracker!")
        print("Have a great day! 😊")
        break

    else:
        print("\n❌ Invalid choice! Please select 1 to 6.")