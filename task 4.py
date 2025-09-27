#4.If Condition 
#4.1. Write a program to determine the BMI Category based on user input. Ask the user to: Enter height in meters Enter weight in kilograms Calculate BMI using the formula: BMI = weight / (height)2 Use the following categories: If BMI is 30 or greater, print "Obesity" If BMI is between 25 and 29, print "Overweight" If BMI is between 18.5 and 25, print "Normal" If BMI is less than 18.5, print "Underweight" Example: Enter height in meters: 1.75 Enter weight in kilograms: 70 Output: "Normal"
height = float(input("enter height in meteres :"))
weight = float(input("enter weight in kilograms :"))
BMI = weight/(height**2)
if BMI >= 30:
    print("Obesity")
elif BMI >= 25:
    print("Overweight")
elif BMI >= 18.5:
    print("Normal")
else:
    print("Underweight")

#4.2.Write a program to determine which country a city belongs
australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
uae = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
india = ["Mumbai", "Bangalore", "Chennai", "Delhi"]
city = input("Enter a city name: ")
if city in australia:
    print(f"{city} is in Australia")
elif city in uae:
    print(f"{city} is in UAE")
elif city in india:
    print(f"{city} is in India")
else:
    print("City not found in the list")


#4.3 .Write a program to check if two cities belong to the same country.
australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
uae = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
india = ["Mumbai", "Bangalore", "Chennai", "Delhi"]
city1 = input("Enter the first city: ")
city2 = input("Enter the second city: ")
if city1 in australia and city2 in australia:
    print("Both cities are in Australia")
elif city1 in uae and city2 in uae:
    print("Both cities are in UAE")
elif city1 in india and city2 in india:
    print("Both cities are in India")
else:
    print("They don't belong to the same country")
