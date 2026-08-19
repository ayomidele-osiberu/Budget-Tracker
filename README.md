# Python Budget Tracker

## Overview

A Python-based budget tracking application designed to help users calculate their net salary, set a monthly budget, record different types of expenses and determine whether they have underspent or overspent.

The application uses CSV file storage to save budget records, allowing users to view previous budgets.

## Features

- Calculate net salary after tax
- Calculate tax based on salary ranges
- Set a monthly budget
- Record monthly expenses
- Track rent
- Track groceries
- Track entertainment
- Track outings
- Track loan repayments
- Track utilities
- Track transport costs
- Track savings
- Calculate total expenses
- Calculate remaining budget
- Identify whether the user has underspent or overspent
- Save budget information to a CSV file
- Automatically create CSV column headings
- View previous budget records
- Menu-driven interface
- Exit functionality

## Technologies Used

- Python
- CSV
- File handling
- OS module

## Key Programming Concepts

- Functions and subroutines
- Conditional statements
- Loops
- User input
- Type conversion
- Arithmetic calculations
- File handling
- CSV data management
- Persistent data storage
- Modular programming
- Input validation
- Debugging

## How It Works

### 1. Budget Calculation

The user enters:

- Name
- Age
- Salary
- Monthly budget
- Rent
- Groceries
- Entertainment
- Outings
- Loan repayments
- Utilities
- Transport
- Savings

The program calculates the user's tax and net salary before calculating their total expenses.

The application then compares total expenses against the user's monthly budget and reports whether they have underspent or overspent.

### 2. Data Storage

Budget information is stored in `Budget.csv`.

The program uses Python's CSV module to write the user's budget information into structured rows.

The application also checks whether the CSV file is empty before adding column headings, preventing the headings from being repeatedly added.

### 3. Previous Budgets

Users can select the previous budgets option from the main menu to read and display previously stored budget records from the CSV file.

### 4. Exit

Users can choose to exit the application through the main menu.

## Example Data Stored

Each budget record stores information including:

- Name
- Age
- Tax
- Salary
- Net salary
- Monthly budget
- Rent
- Groceries
- Entertainment
- Outings
- Loans
- Utilities
- Transport
- Savings
- Total expenses
- Remaining/overspent amount

## What I Learned

Through developing this project, I gained practical experience using Python to build an application that performs calculations and manages structured user data.

I developed my understanding of:

- Functions and program structure
- Conditional logic
- Mathematical calculations
- CSV file handling
- Reading and writing persistent data
- Managing multiple categories of user information
- Creating menu-driven applications
- Debugging and testing

## Challenges

One of the main challenges was managing multiple pieces of financial data and ensuring that the calculations were performed correctly.

I also worked with CSV files to make sure budget information could be stored and retrieved between program sessions.

Another challenge was ensuring that the CSV file was correctly structured, including adding column headings only when the file was initially created.

## Future Improvements

- Add stronger input validation
- Add spending categories and summaries
- Add monthly spending comparisons
- Add graphical representations of spending
- Add budget warnings when spending approaches the limit
- Add the ability to edit previous budgets
- Add the ability to delete budget records
- Improve the user interface
- Replace CSV storage with a database
