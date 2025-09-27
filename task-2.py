#task 2: Numbers 
#2.1 Write a function that takes two arguments, 145 and 'o' , and uses the format function to return a formatted string. Print the result. Try to identify the representation used.
def format_number(num, rep):
    result = format(num, rep)
    return result

print(format_number(145, 'o'))

#2.2 In a village, there is a circular pond with a radius of 84 meters. Calculate the area of the pond using the formula
import math
r = 84
math.pi = 3.14
area = math.pi * r**2
print(area)
# Bonus: water capacity
water_per_sq_meter = 1.4
total_water = area * water_per_sq_meter

# Print as integer
print("Total Water (liters):", int(total_water))

#2.3.If you cross a 490 meterlong street in 7 minutes, calculate your speed in meters per second
distance = 490
time = 7*60
speed = distance/time
print(speed)