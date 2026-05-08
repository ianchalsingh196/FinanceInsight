#Expense Tracker Project

expenses = [] #list of all dictionary in form of expenses
print("Welcome to Expense Tracker : Don't use too much money")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice : "))

# ADD Expense
    if(choice == 1):
        date = input("Which Date? : ")
        category = input("Which Category? (Food, Travel, Makeup , Other) : ")
        description = input("Enter short description : ")
        amount= float(input("Enter the Amount! : "))

        expense = {
            "date": date,
            "category" :category,
            "description" : description,
            "amount" : amount
        }

        expenses.append(expense)
        print("\n Expense is added successfully!!")

#2. VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expenses) == 0):
            print("No Expenses Added.")
        else:
            print("==== YOUR ALL EXPENSES ====")
            count = 1
            for eachCost in expenses:
                print(f"Cost Number {count} -> {eachCost["date"]}, {eachCost["category"]}, {eachCost["description"]}, {eachCost["amount"]}")
                count = count + 1

#3. View Total Spending
    elif(choice == 3):
        total = 0
        for eachCost in expenses:
            total = total + eachCost["amount"]
        print("\n TOTAL COST = ", total)

#4.EXIT
    elif(choice == 4):
        print("Thankyou for Coming..")
        break
    else:
        print("Invalid Choice. Try Again!!")
