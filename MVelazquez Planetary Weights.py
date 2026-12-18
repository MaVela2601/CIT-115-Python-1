# Name: Matthew Velazquez
# Assighment: Planetary Weights
# Reflection:
# 1. What I liked about the assignment was how quickly I was able to figure out how to format the code. I also liked the end result when I was able to succesfully run the code. 
# 2.One thing I can say I struggled with was confindence. Soon after reading the assignment, I had doubts of being able to complete the task. Writing it by hand gave me a clearer understanding
# on how to properly format the code.
# 3. I used it's formatting to make each planet's name and weight line up neatly in columns which makes the output easier to read and match the sample.
# 4. How to properly name variables and it's importance.
#    How to make mathmatical calculations using Python
#    How to properly format and display an output. Also format into columns correctly 

# Input:
sNameMV=input("Whats is your name?")
fHumanWeightMV=float(input("How much do you weigh?"))

#Weight factors of other planets:
fMERCURY_FACTOR=0.38
fVENUS_FACTOR=0.91
fMOON_FACTOR=0.165
fMARS_FACTOR=0.38
fJUPITAR_FACTOR=2.34
fSATURN_FACTOR=0.93
fURANUS_FACTOR=0.92
fNEPTUNE_FACTOR=1.12
fPLUTO_FACTOR=0.066

#Convert:
fMercuryWeightMV=fHumanWeightMV*fMERCURY_FACTOR
fVenusWeightMV=fHumanWeightMV*fVENUS_FACTOR
fMoonWeightMV=fHumanWeightMV*fMOON_FACTOR
fMarsWeightMV=fHumanWeightMV*fMARS_FACTOR
fJupiterWeightMV=fHumanWeightMV*fJUPITAR_FACTOR
fSaturnWeightMV=fHumanWeightMV*fSATURN_FACTOR
fUranusWeightMV=fHumanWeightMV*fURANUS_FACTOR
fNeptuneWeightMV=fHumanWeightMV*fNEPTUNE_FACTOR
fPlutoWeightMV=fHumanWeightMV*fPLUTO_FACTOR

#Output:
print(sNameMV,"these are your weights on our Solar System's planets:")
print(format("Weight on Mercury:","25s"),format(fMercuryWeightMV,'10.2f'))
print(format("Weight on Venus:","25s"),format(fVenusWeightMV,'10.2f'))
print(format("Weight on Moon:","25s"),format(fMoonWeightMV,'10.2f'))
print(format("Weight on Mars:","25s"),format(fMarsWeightMV,'10.2f'))
print(format("Weight on Jupiter:","25s"),format(fJupiterWeightMV,'10.2f'))
print(format("Weight on Saturn:","25s"),format(fSaturnWeightMV,'10.2f'))
print(format("Weight on Uranus:","25s"),format(fUranusWeightMV,'10.2f'))
print(format("Weight on Neptune:","25s"),format(fNeptuneWeightMV,'10.2f'))
print(format("Weight on Pluto:","25s"),format(fPlutoWeightMV,'10.2f'))
