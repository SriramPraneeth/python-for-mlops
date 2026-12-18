"""
4. Write a BMI calculator that takes weight (kg) and height (m)
, computes BMI, and prints the
category (underweight / normal / overweight / obese).
"""

weight = float(input("Please Enter weight in Kgs: "))
height = float(input("please enter Height in Meters: "))

bmi = weight / (height**2)
print(f" BMI is {bmi:.3f}")

if bmi < 18.5:
    print(" UnderWeight")
elif bmi < 25:
    print(" Health Weight")
elif bmi < 30:
    print("OverWeight")
else:
    print("Obese")
