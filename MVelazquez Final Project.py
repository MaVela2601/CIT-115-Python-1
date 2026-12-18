# Name: Matthew Velazquez
# Assignment: Final Project
# Reflecion:
# 1. I actually did like this assignment. I can apprieciate the look and it feels like I was   
#    creating my own ATM code.
#
# 2. My main struggle was organization and cleaniness. Although I have each section labled. I
#    feel the code became a bit congested and can get lost if you dont know what your doing.
#
# 3. Throughout this semester, I have learned alot about Python and how different programming 
# concepts work together. My previous assignments helped me understand variables, data types, 
# calculations, loops and functions. As assignements became more challenging, i learned how 
# important it is to organize my codes and break larger pieces into smaller steps. This banking 
# project gave me the chance to use these skills together. As challenging as it became, I feel 
# these past assignments prepared me for this final project and gave me a better understanding 
# of programming.

#TRANSACTION HISTORY LIST:

TransactionHistoryMV = []
InterestHistoryMV = []

#INPUT:

def PromptForInputMV(prompt):
    while True:
        try:
            fValueMV = float(input(prompt))
            if fValueMV > 0:
                break
            else:
                print("Input must be a positive numeric value.")
        except ValueError:
            print("Input must be a positive numeric value.")
    return fValueMV

#DEPOSIT:

def DepositMV(fBalanceMV):
    fDepositAmountMV = PromptForInputMV("Enter deposit amount:")
    fCurrentBalanceMV = fDepositAmountMV + fBalanceMV

    TransactionHistoryMV.append(fDepositAmountMV)
    print(f"Deposit successful! New balance: ${fCurrentBalanceMV:>15,.2f}")

    return fCurrentBalanceMV

#WITHDRAW:

def WithDrawMV(fBalanceMV):
    while True:
            fWithDrawAmountMV = PromptForInputMV("Enter withdrawal amount:")
            if fWithDrawAmountMV <= fBalanceMV:
                 fNewCurrentBalanceMV = fBalanceMV - fWithDrawAmountMV
                 break
            else:
                print("Insufficient funds.")

    TransactionHistoryMV.append(fWithDrawAmountMV * -1)
    print(f"Withdrawal successful! New balance: ${fNewCurrentBalanceMV:>15,.2f}")

        
    return fNewCurrentBalanceMV

#CHECK BALANCE:

def CheckBalanceMV(fBalanceMV):
    print(f"Current balance: ${fBalanceMV:,.2f}")

#TRANSACTION HISTORY:


def TransactionHistoryMVDisplayMV():

    print("TRANSACTION HISTORY:")
    print("+" + "-" * 60 + "+")
    fTotalDepositMV = 0
    fTotalWithdrawalsMV = 0
    fTotalInterestMV = 0
    for fTransactionMV in TransactionHistoryMV:
        if fTransactionMV > 0:
            fTotalDepositMV += fTransactionMV
        else:
            fTotalWithdrawalsMV += abs(fTransactionMV)

    for fInterestMV in InterestHistoryMV:
         if fInterestMV > 0:
            fTotalInterestMV += fInterestMV
    fTotalDepositMV -= fTotalInterestMV
        
    print(f" {'Deposited:':<12} ${fTotalDepositMV:>15,.2f}")
    print(f" {'Withdrew:':<12} ${fTotalWithdrawalsMV:>15,.2f}")
    print(f" {'Interest:':<12} ${fTotalInterestMV:>15,.2f}")
    print("+" + "-" * 60 + "+")

#INTEREST APPLICATION:

def InterestApplicationMV(fBalanceMV):
    if fBalanceMV == 0:
        print("Balance is 0. No interest will be calculated.")
        return fBalanceMV
    else:
        fInterestRateMV = PromptForInputMV("Enter interest rate:")
        fMonthlyInterestRateMV = (fInterestRateMV / 12) / 100
        fInterestAmountMV = fMonthlyInterestRateMV * fBalanceMV
        fUpdatedBalanceMV = fInterestAmountMV + fBalanceMV
            
        TransactionHistoryMV.append(fInterestAmountMV)
        InterestHistoryMV.append(fInterestAmountMV)
        print(f"{'Interest Applied:':<12} {fInterestAmountMV:>15,.2f}! {'New Balance:':<12} ${fUpdatedBalanceMV:>5,.2f}")
        return fUpdatedBalanceMV

#PRODUCE STATEMENT:

def ProduceStatementMV(fBalanceMV):
    file = open("MVBankStatement.txt", "w")
    file.write("Matt V's Python Mini Banking System\n")
    file.write("TRANSACTION HISTORY:\n")
    for fTransactionMV in TransactionHistoryMV:
        if fTransactionMV in InterestHistoryMV:
            file.write(f"Interest: ${fTransactionMV:,.2f}\n")
        elif fTransactionMV < 0:
            file.write(f"Withdrawal: ${abs(fTransactionMV):,.2f}\n")
        else:
            file.write(f"Deposit: ${fTransactionMV:,.2f}\n")

    file.write(f"Number of Transactions: {len(TransactionHistoryMV)}\n")
    file.write(f"Ending Balance: ${fBalanceMV:,.2f}\n")
    file.close()
    
#MAIN:

def main():

    fStartingBalanceMV = 0.00
    fCurrentBalanceMV = fStartingBalanceMV
    print("Welcome to Matt V's Python Mini Banking System")

    while True:
        print("\n1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Apply Interest")
        print("6. Exit")
        try:
            iChoiceMV = int(input("Choose an option (1-6):"))
        except ValueError:
            continue
        if iChoiceMV == 1:
            fCurrentBalanceMV = DepositMV(fCurrentBalanceMV)
        elif iChoiceMV == 2:
            fCurrentBalanceMV = WithDrawMV(fCurrentBalanceMV)
        elif iChoiceMV == 3:
            CheckBalanceMV(fCurrentBalanceMV)
        elif iChoiceMV == 4:
            TransactionHistoryMVDisplayMV()
        elif iChoiceMV == 5: 
            fCurrentBalanceMV = InterestApplicationMV(fCurrentBalanceMV)
        elif iChoiceMV == 6:
            ProduceStatementMV(fCurrentBalanceMV)
            print("Thank you for using the banking system and Statement Generated. Goodbye!")
            break
        else:
            continue

main()
        
        

        

           
            
       









































        
