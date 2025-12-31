#                                                        TASK1
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

'''
Formula:-
BMI = weight in kg/(height*height in meters)
Types of conditions to decide BMI Category:-
Conditions:-
                < 16.0    Severely Underweight 
                16.0 - 18.4   Underweight
                18.5 - 24.9   Normal
                25.0 - 29.9   Overweight
                30.0 - 34.9   Moderately Obese
                35.0 - 39.9   Severely Obese
                > 39.9   Morbidly Obese
'''
if height > 0 and weight >0:
    BMI_Calculation = (weight)/(height*height)
    if BMI_Calculation < 16.0:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Severely Underweight.")
    elif BMI_Calculation <= 18.4:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Underweight.")
    elif BMI_Calculation  <= 24.9:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Normal.")
    elif BMI_Calculation  <= 29.9:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Overweight.")
    elif BMI_Calculation  <= 34.9:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Moderately Obese.")
    elif BMI_Calculation  <= 39.9:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Severely Obese.")
    else:
        print(f"Your BMI is = {BMI_Calculation:.2}\n Category = Morbidly Obese.")
else:
    print("Enter Correct Values.")
    