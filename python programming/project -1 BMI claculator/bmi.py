def calculate_bmi(weight, height):
    try:
        weight = float(weight)
        height = float(height)

        if weight <= 0 or height <= 0:
            return None, "Weight and Height must be greater than 0"

        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        return bmi, category

    except ValueError:
        return None, "Enter valid numbers"