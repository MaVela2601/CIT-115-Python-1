# Name: Matthew Velazquez
# Assignment: Temperature Coverter Code
# Reflection: 
# 1. I liked how much this assignment made me think. This assignment was definetly more
#   challenging than the others.
#
# 2. One thing I did struggle with was the "Temp can not be > than 212 and 100" part.
#    I got multiple errors and mistakes that didnt match the samples.
#
# 3. if/else and if/elif/else works by matching the entered data with the correct true or
#     false statements. if/else have 2 possible outcomes while if/elif/else have multiple
#     possible outcomes. I used if/elif/else for most of my code. 
#
# 4. 1. How to use if/elif/else statements and their importance in coding.
#    2. How to convert temperatures between Fahrenheit and Celsius.
#    3. Using condtions properly to prevent errors.

# Named Constants
fFAHRENHEIT_MAXMV = 212
fCELSIUS_MAXMV = 100

# Input

print("Matt V.'s Temp Converter:")
fEnteredTempMV = float(input("Enter a temperature:"))
iTempConversionMV = input("Is them temp F for Fahrenheit or C for Celsius?")

# Conversion:

if iTempConversionMV == "C" or iTempConversionMV == "c":
    if fEnteredTempMV >= fFAHRENHEIT_MAXMV:
        print("Temp can not be > than 212")
    else:
        fFahrenheitMV = ((9.0 / 5.0) * fEnteredTempMV) + 32
        print(f"The Fahrenheit equivalent is: {fFahrenheitMV: ,.1f}") 

elif iTempConversionMV == "F" or iTempConversionMV == "f":
    if fEnteredTempMV >= fCELSIUS_MAXMV:
        print("Temp can not be > then 100")
    else:
        fCelsiusMV = (5.0/9) * (fEnteredTempMV - 32)
        print(f" The Celsius equivalent is: {fCelsiusMV: ,.1f}")

else: print("Enter a F or C")
