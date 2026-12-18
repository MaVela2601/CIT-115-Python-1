# Name: Matthew Velazquez 
# Assignment: Compound Interest
#Reflection:
# 1. I like the challenge that this assignment gave of being able to find the correct formula to calculate.
# 2. One Thing I did struggle with was actually writing the correct math formula. There were mulitple times my calculations
#    gave me a different answer.
# 3. You need () to tell Python which parts of the formula to calculate together first.
# 4. 1.The importance of using parentheses in formulas.
#    2.How to use a named canstant to covert a number into a mathmatical percentage. Also how to write a single line formula with a named constant
#       instead of using two formulas.
#    3. How to display a number with a thousands separator and specific number of decimal point.

# Named Constants:
fPERCENT_DIVIDOR=100.00

#Input:

fPrincipleInvestmentMV=float(input("Enter the starting principle:"))
fInterestRateMV=float(input("Enter the annual interest rate:"))
fInterestCompoundMV=float(input("How many times per year is the interest compounded?"))
iInterestYearsMV=int(input("For how many years will the account earn interest?"))

#Convert:

fFutureValueMV = fPrincipleInvestmentMV * (1+ fInterestRateMV / fPERCENT_DIVIDOR /fInterestCompoundMV) ** (fInterestCompoundMV * iInterestYearsMV)



#Output

print(f"At the end of {iInterestYearsMV} years you will have $ {fFutureValueMV:,.2f}")
