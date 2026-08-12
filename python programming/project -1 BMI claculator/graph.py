import matplotlib.pyplot as plt
from database import get_bmi_values

def show_graph():
    data = get_bmi_values()

    if not data:
        print("No records found.")
        return

    ids = [row[0] for row in data]
    bmi = [row[1] for row in data]

    plt.figure(figsize=(7, 4))
    plt.plot(ids, bmi, marker="o")
    plt.title("BMI History")
    plt.xlabel("Record ID")
    plt.ylabel("BMI")
    plt.grid(True)
    plt.show()