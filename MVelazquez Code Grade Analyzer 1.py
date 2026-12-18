# Name: Matthew Velazquez
# Assignemnt: Code Grade Analyzer
# Reflection: 
# 1. What I liked about this assignment was being able to complete the task and the sense of accomplishment completing it.
# 2. I think the most challeging thing for me at first was the low grade average and finding how to be able to eliminate any lowest test score.
#    Then I was having trouble clearing name variable errors. 
# 3. I learned that I had to write an if statement for each possible low test score out of the 4. If one was missing the programning wouldn'nt
#    have considered it a variable and become confused. I used 4 if staemtns to find the Low Grade Average and was able to organize it to only need
#    to calculation once and not 4 times.
# 4. 1. The difference of went to use = and == when creating if statements.
#    2. The comparison between and/or. and needs both statements to be true while or only needs one.
#    3. Ways to eliminate redundancy and have your code run faster. 

#Input:

sName = input("Name of person that we are calculating the grades for:")
iTestScore1MV = int(input("Test 1:"))
iTestScore2MV = int(input("Test 2:"))
iTestScore3MV = int(input("Test 3:"))
iTestScore4MV = int(input("Test 4:"))

if iTestScore1MV <= 0 or iTestScore2MV <= 0 or iTestScore3MV <= 0 or iTestScore4MV <= 0:
        print("Test scores must be greater than 0")
        raise SystemExit

sLowGradeDropMV = input("Do you wish to Drop the Lowest Grade Y or N?")

#Analyze:

if sLowGradeDropMV == "Y" or sLowGradeDropMV == "y":
    if iTestScore1MV <= iTestScore2MV and iTestScore1MV <= iTestScore3MV and iTestScore1MV <= iTestScore4MV:
        iDroppedScoreMV = iTestScore1MV
            
    elif iTestScore2MV <= iTestScore1MV and iTestScore2MV <= iTestScore3MV and iTestScore2MV <= iTestScore4MV:
          iDroppedScoreMV = iTestScore2MV

    elif iTestScore3MV <= iTestScore2MV and iTestScore3MV <= iTestScore1MV and iTestScore3MV <= iTestScore4MV:
          iDroppedScoreMV = iTestScore3MV

    else:
        iDroppedScoreMV = iTestScore4MV

    iLowGradeAverageMV = (iTestScore1MV + iTestScore2MV + iTestScore3MV + iTestScore4MV - iDroppedScoreMV) / 3

    iSelectedAverageMV = iLowGradeAverageMV
    print(f"{sName} test average is: {iLowGradeAverageMV: ,.1f}")

  

elif  sLowGradeDropMV == "N" or sLowGradeDropMV == "n":
          iGradeAverageMV = (iTestScore1MV + iTestScore2MV + iTestScore3MV + iTestScore4MV) / 4
          iSelectedAverageMV = iGradeAverageMV  
          print(f"{sName} test average is: {iGradeAverageMV: ,.1f}")
      
else:
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

# Grade Letter:

if iSelectedAverageMV >= 97.0: 
    sLetterGradeMV = "A+"

elif iSelectedAverageMV >= 94.0: 
    sLetterGradeMV = "A"
       
elif iSelectedAverageMV >= 90.0: 
    sLetterGradeMV = "A-"

elif iSelectedAverageMV >= 87.0: 
    sLetterGradeMV = "B+"
       
elif iSelectedAverageMV >= 84.0: 
    sLetterGradeMV = "B"
       
elif iSelectedAverageMV >= 80.0: 
    sLetterGradeMV = "B-"

elif iSelectedAverageMV >= 77.0:
    sLetterGradeMV = "C+"

elif iSelectedAverageMV >= 74.0:  
     sLetterGradeMV = "C"
       
elif iSelectedAverageMV >= 70.0: 
     sLetterGradeMV = "C-"

elif iSelectedAverageMV >= 67.0:  
    sLetterGradeMV = "D+"

elif iSelectedAverageMV >= 64.0: 
    sLetterGradeMV = "D"

elif iSelectedAverageMV >= 60.0: 
    sLetterGradeMV = "D-"

else:
    sLetterGradeMV = "F"

print("Letter Grade for test is", sLetterGradeMV)




    
























