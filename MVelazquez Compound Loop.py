# Name: Matthew Velazquez
# Assignment: Compound Loops
#Reflection: 
# 1. What I liked about the assighment is the display of the output. I like how the print format displayed
#    the columns and rows of the balances.
#
# 2. One thing I did struggle with was probally the formula. I didnt understand how many new variables
#    I was gonna need to create to produce the correct output.
#
# 3. In this assignment I used both while and for loops. I used while loops for the input staements,
#    to ensure the user had an unlimited amount of tries to give the correct data. I used a for loops
#    for the formula because I was gonna be calculating with a specific number of months.
#
# 4. There is a totale of 6 loops in my code.
#
# 5. 1. Learned the difference between while and for loops and its importance.
#    2. Learned the formula for converting a annual interest rate into a monthly interest rate.
#    3. How to give an unlimited ammount of tries on a statement wehn the data is incorrect and
#       how to break out of that loop when the data is validated.

#Constant:

PERCENT_DIVISIONMV = 100.00
MONTHS_IN_YEARMV = 12

#Input:

while True:
    try:
        fOriginalDepositMV = float(input("What is the Original Deposit (positive value):"))
        if fOriginalDepositMV > 0:
            break
        else:
            print("Input must be a positve numeric value.")
    except ValueError:
        print("Input must be a positve numeric value.")

while True:
    try:
        fInterestRateMV = float(input("What is the Interest Rate (positive value):"))
        if fInterestRateMV > 0:
            break
        else:
            print("Input must be a positve numeric value.")
    except ValueError:
        print("Input must be a positve numeric value.")

while True:
    try:
        iMonthCountMV = int(input("What is the Number of Months (positive value):"))
        if iMonthCountMV > 0:
            break
        else:
            print("Input must be a positve numeric value.")
    except ValueError:
        print("Input must be a positve numeric value.")

while True:
    try:
        fGoalAmountMV = float(input("What is the Goal Amount (can enter 0 but not negative):"))
        if fGoalAmountMV >= 0:
            break
        else:
            print("Input must be a positve numeric value.")
    except ValueError:
        print("Input must be a positve numeric value.")

#Conversion:

fMonthlyInterestRateMV = fInterestRateMV / PERCENT_DIVISIONMV / MONTHS_IN_YEARMV

fAccountBalanceMV = fOriginalDepositMV

for iMonthsMV in range (1,iMonthCountMV + 1):

    fMonthlyInterestValueMV = fAccountBalanceMV * fMonthlyInterestRateMV

    fAccountBalanceMV = fAccountBalanceMV + fMonthlyInterestValueMV

    print(f"Month {iMonthsMV}: Account Balance is: ${fAccountBalanceMV:,.2f}")

#Goal

if fGoalAmountMV > 0:

    iMonthsToGoalMV = 0

    fGoalAccountBalanceMV = fOriginalDepositMV

    while fGoalAccountBalanceMV < fGoalAmountMV:

          fMonthlyInterestValueMV = fGoalAccountBalanceMV * fMonthlyInterestRateMV

          fGoalAccountBalanceMV = fGoalAccountBalanceMV + fMonthlyInterestValueMV

          iMonthsToGoalMV = iMonthsToGoalMV + 1

    print(f"It will take: {iMonthsToGoalMV:,} months to reach the goal of ${fGoalAmountMV:,.2f}")




































