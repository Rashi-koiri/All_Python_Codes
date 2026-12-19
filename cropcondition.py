
nitrogen = float(input("Enter nitrogen value: "))

temperature = float(input("Enter temperature: "))

rainfall = float(input("Enter rainfall: "))

if nitrogen < 40:
    print("Nitrogen level is low")

elif nitrogen > 100:
    print("Nitrogen level is high")

else:
    print("Nitrogen level is within the selected range")


if temperature < 15:
    print("Temperature is low")

elif temperature > 35:
    print("Temperature is high")

else:
    print("Temperature is within the selected range")


if rainfall < 50:
    print("Rainfall is low")

elif rainfall > 200:
    print("Rainfall is high")

else:
    print("Rainfall is within the selected range")
