# Name: Matthew Velazquez
# Assignment: Paint Estimator
# Reflection: 
# 1. One thing i did like was the realization of everything we have learned this semester being used in this one code.
#   To see it all layed out and organized is something to appreciate.
#
# 2. I feel like I definetly struggled with this topic. Creating the with open part was a struggle for me to understand and
#    creating the def main ():. I had an easier time creating the functions for the main ():.
#
# 3. A function is a reusable piece of code that is used to perform a specific task. It is used to create a function once
#    and call it whenever you need it instead of rewriting the same code. You use keywords such as def followed by function
#    names inside parentheses called parameters.  
# 
# 4. 1. Code Reuse.
#    2. Organization.
#
import math

#CONSTANTS:

CT_TAXRATEMV = .06
MA_TAXRATEMV = .0625
ME_TAXRATEMV = .085
NH_TAXRATEMV = .0
RI_TAXRATEMV = .07
VT_TAXRATEMV = .06
NO_STATE_TAXMV = 0.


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

#CALCULATIONS:

def getGallonsOfPaintMV(fWallSpaceMV, fFeetPerGallonMV):
    iTotalGallonsMV = math.ceil (fWallSpaceMV / fFeetPerGallonMV)
    return iTotalGallonsMV

def getLaborHoursMV(fLaborHoursMV, fTotalGallonsMV):
    fTotalLaborHoursMV = fLaborHoursMV * fTotalGallonsMV
    return fTotalLaborHoursMV
    
def getLaborCostMV(fTotalLaborHoursMV, fLaborChargeMV):
    fTotalLaborCostMV = fTotalLaborHoursMV * fLaborChargeMV
    return fTotalLaborCostMV
    
def getPaintCostMV(iTotalGallonsMV, fPaintPriceMV):
    fTotalPaintCostMV = iTotalGallonsMV * fPaintPriceMV
    return fTotalPaintCostMV

def getSalesTaxMV(fTotalLaborCostMV, fTotalPaintCostMV,sStateMV):
    if sStateMV == "CT" or sStateMV == "ct": 
        fTaxRateMV = CT_TAXRATEMV

    elif sStateMV == "MA" or sStateMV == "ma": 
        fTaxRateMV = MA_TAXRATEMV

    
    elif sStateMV == "ME" or sStateMV == "me": 
        fTaxRateMV = ME_TAXRATEMV

    
    elif sStateMV == "NH" or sStateMV == "nh": 
        fTaxRateMV = NH_TAXRATEMV
        
    elif sStateMV == "RI" or sStateMV == "ri": 
        fTaxRateMV = RI_TAXRATEMV

    
    elif sStateMV == "VT" or sStateMV == "vt": 
        fTaxRateMV = VT_TAXRATEMV

    else:
        fTaxRateMV = NO_STATE_TAXMV

    fTotalSalesTaxMV = (fTotalLaborCostMV + fTotalPaintCostMV) * fTaxRateMV
    return fTotalSalesTaxMV

def showCostEstimateMV(iTotalGallonsMV,fTotalLaborHoursMV,fTotalLaborCostMV,fTotalPaintCostMV,fTotalSalesTaxMV,fTotalCostMV,sNameMV):

    print(f"Gallons of paint: {iTotalGallonsMV:d}")
    print(f"Hours of labor: {fTotalLaborHoursMV:.1f}")
    print(f"Paint charges: ${fTotalPaintCostMV:,.2f}")
    print(f"Labor charges: ${fTotalLaborCostMV:,.2f}")
    print(f"Tax: ${fTotalSalesTaxMV:,.2f}")
    print(f"Total cost: ${fTotalCostMV:,.2f}")

    with open(f"{sNameMV}_PaintJobOutput.txt", "w") as file:
        file.write(f"Gallons of paint: {iTotalGallonsMV:d}\n")
        file.write(f"Hours of labor: {fTotalLaborHoursMV:.1f}\n")
        file.write(f"Paint charges: ${fTotalPaintCostMV:,.2f}\n")
        file.write(f"Labor charges: ${fTotalLaborCostMV:,.2f}\n")
        file.write(f"Tax: ${fTotalSalesTaxMV:,.2f}\n")
        file.write(f"Total cost: ${fTotalCostMV:,.2f}\n")

    print(f"File:{sNameMV}_PaintJobOutput.txt was created")
#OUTPUT:

def main():
    fWallSpaceMV = getFloatInputMV("Enter wall space in square feet:")
    fPaintPriceMV = getFloatInputMV("Enter paint price per gallon:")
    fFeetPerGallonMV = getFloatInputMV("Enter feet per gallon:")
    fLaborHoursMV = getFloatInputMV("How many labor hours per gallon:")
    fLaborChargeMV = getFloatInputMV("Labor charge per hour:")

    sStateMV = input("State job is in:")
    sNameMV = input("Customer Last Name:")
     
    iTotalGallonsMV = getGallonsOfPaintMV(fWallSpaceMV, fFeetPerGallonMV)
    fTotalLaborHoursMV = getLaborHoursMV(fLaborHoursMV, iTotalGallonsMV)
    fTotalLaborCostMV = getLaborCostMV(fTotalLaborHoursMV, fLaborChargeMV)
    fTotalPaintCostMV = getPaintCostMV(iTotalGallonsMV, fPaintPriceMV)
    fTotalSalesTaxMV = getSalesTaxMV(fTotalLaborCostMV, fTotalPaintCostMV,sStateMV)
    fTotalCostMV = fTotalLaborCostMV + fTotalPaintCostMV + fTotalSalesTaxMV
    showCostEstimateMV(iTotalGallonsMV,fTotalLaborHoursMV,fTotalLaborCostMV,fTotalPaintCostMV,fTotalSalesTaxMV,fTotalCostMV,sNameMV)

main()




