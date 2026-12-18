# Name: Matthew Velazquez
# Assignment: Real Estate with List
#Reflection: 
# 1. I enjoyed seeing the program calculate the minumum, maximum, average, and median 
#    automatically.
#
# 2. One thing that I struggled with was formatting the output to look more organize. I tried 
#    multiple different ways but couldnt get the result to aligne how I wanted them to.
#    UPDATE: I found my issue and formatting is now working. Duplicate output statement.
#
# 3. A list is used to store multiple peices ofimformation in one variable. It allows you to 
#    add, remove, and organize values as needed.
#
# 4. A list could have been used in the Grade Analyzer Assignment.It would have allowed you
#    to grade as many test you want at once and wouldn't have to creat seperate variable for 
#    each test score.

#CONSTANT:

SALES_COMMISSIONMV = 0.03

#INPUT:


def getFloatInputMV(prompt):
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

def mainMV():
    fSalesPriceListMV = []

    while True:
        fSalesPriceMV = getFloatInputMV("Enter property sales value:")

        fSalesPriceListMV.append(fSalesPriceMV)

        while True:
            sContinueMV = input("Enter another value Y or N:").upper()
            if sContinueMV == "Y":
                break
            elif sContinueMV == "N":
                break
            else:
                continue

        if sContinueMV == "N":
            break

    fSalesPriceListMV.sort()
    
#PRICE CALCULATIONS:

    fMinSalesMV = min(fSalesPriceListMV)

    fMaxSalesMV = max(fSalesPriceListMV)
    
    fSumSalesMV = sum(fSalesPriceListMV) 

    fAverageSalesMV =  fSumSalesMV / len(fSalesPriceListMV)

    fMediumSalesMV = getMedianMV(fSalesPriceListMV)

    fSalesCommissionMV = fSumSalesMV * SALES_COMMISSIONMV

#OUTPUT:

    for iCountMV, fSalesPriceMV in enumerate(fSalesPriceListMV, start = 1):
        print(f"Property {iCountMV:<3} ${fSalesPriceMV:>15,.2f}")

    print(f"{'Minimum:':<12} ${fMinSalesMV:>15,.2f}")   

    print(f"{'Maximum:':<12} ${fMaxSalesMV:>15,.2f}")   

    print(f"{'Total:':<12} ${fSumSalesMV:>15,.2f}")

    print(f"{'Average:':<12} ${fAverageSalesMV:>15,.2f}")

    print(f"{'Medium:':<12} ${fMediumSalesMV:>15,.2f}")

    print(f"{'Commission:':<12} ${fSalesCommissionMV:>15,.2f}")



def getMedianMV(fSalesPriceListMV):

    iListLengthMV = len(fSalesPriceListMV)

    if iListLengthMV % 2 == 0:

        fFirstMiddleMV = fSalesPriceListMV[iListLengthMV // 2 - 1]

        fSecondMiddleMV = fSalesPriceListMV[iListLengthMV // 2]

        fMediumSalesMV = (fFirstMiddleMV + fSecondMiddleMV) / 2

    else:
        fOddMiddleMV = fSalesPriceListMV[iListLengthMV // 2]

        fMediumSalesMV = fOddMiddleMV

    return fMediumSalesMV 
        


mainMV()




















































































    
