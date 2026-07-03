def calculate_bmi(weight, height):

    bmi = weight / ((height/100)**2)

    if bmi < 18.5:
        status = "Underweight"

    elif bmi < 25:
        status = "Normal"

    elif bmi < 30:
        status = "Overweight"

    else:
        status = "Obese"

    return f"""
BMI: {round(bmi,2)}

Status: {status}
"""