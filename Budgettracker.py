import csv
import os

# Forces the script to save everything into the folder where this .py file lives
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BUDGET_FILE = os.path.join(SCRIPT_DIR, "Budget.csv")

print("Your Budget.csv will save directly inside this folder:", SCRIPT_DIR)
def BudgetCalculation():

    tax = 0
    name = input("What's your name")
    age = input("What's your age")
    salary = float(input("Please enter your salary"))
    if salary <= 1047.50:
        print(" No tax for you")
    elif salary <= 4189.17:
        tax = (salary - 1047.50)*0.20
    elif salary > 4189.17:
         tax = ((4189.17 - 1047.50) * 0.20) + ((salary - 4189.17) * 0.40)

    netsalary = salary - tax
    print("Your net salary is £", netsalary)


    Budget = float(input("Enter your monthly budget"))

    
    monthlyrent = float(input("How much did you spend on rent"))
    monthlygroceries = float(input("How much did you spend on groceries"))
    monthlyentertainment = float(input("How much did you spend on entertainemnt such as  netflix"))
    monthlyoutings = float(input("How much did you spend going out"))
    loanrepayments = float(input("How much did you spend on loans"))
    monthlyutlities = float(input("How much did you spend on utilities"))
    Transport = float(input("How much did you spend on transport"))
    Savings = float(input("How much did you save for future"))


    Expenses = ( 
        +monthlyrent
        +monthlygroceries 
        +monthlyentertainment 
        +monthlyoutings 
        +loanrepayments 
        +monthlyutlities 
        +Transport
        +Savings
    )
    
    print("Your expenses are ", Expenses)
    Leftover = Budget - Expenses

    if Budget > Expenses:
        print("You have underspent £", Leftover)
    if Expenses > Budget:
        print("You have overspent £", abs(Leftover))#abs keeped the overspent value positive
        

    with open("Budget.csv", "a", newline = "") as file: 
       writer =csv.writer(file)

       if file.tell() == 0:
           writer.writerow([
               "Name", "Age", "Tax","Salary", "Netsalary", "Budget", "Rent", "Groceries", "Entertainment",
               "Outings", "Loans", "Utiltiies", "Transport", "Savings", "Total Expenses","Leftover" 
               ])

       writer.writerow([
            name,
            age,
            tax,
            salary,
            netsalary,
            Budget,
            monthlyrent,
            monthlygroceries,
            monthlyentertainment,
            monthlyoutings,
            loanrepayments,
            monthlyutlities,
            Transport,
            Savings,
            Expenses,
            Leftover,
       ])
       

        
def PreviousBudget():

    with open("Budget.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def Quit():
    option = input("Do you wanna quit the program?").lower()
    if option == "yes":
        print("Ok then. Goodbye")
        exit()
    elif option == "No":
        print("Glad to see you are here")
        MainMenu()
    else:
        print("I can see you need some time so i will redirect you back to MainMenu.................")
        MainMenu()
    
def MainMenu():
    print("Welcome to the budget tracker system.Please enter your choice")
    print("Options are = 1. Calculate a budget \n  2. View previous budgets \n 3. Exit")
    userchoice = int(input("Please pick your choice by inputting the number of the choice"))
    if userchoice == 1:
        print("Redirecting you to Budget Calculation.............")
        BudgetCalculation()
    if userchoice == 2:
        print("Redirecting you to Previous Budgets.............")
        PreviousBudget()
    if userchoice == 3:
        Quit()






MainMenu()
