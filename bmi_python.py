weight = float(input("Enter weight: "))
age = int(input("Enter age: "))

bmi = weight / (1.75 ** 2)
print("BMI:", bmi)

with open("bmi_records.txt", "a") as f:
    f.write(f"Age: {age}, Weight: {weight}, BMI: {bmi}\n")

