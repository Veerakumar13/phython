 # division
num3 = float(input("enter the dividend for division: "))
num4 = float(input("enter the divisor for division: "))
if num4 == 0:
    print("error: division by Zero is not allowed.")
else:
    div_result = num3 / num4
    print(f"division: {num3} / {num4} = {div_result}")
