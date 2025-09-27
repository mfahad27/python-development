#5 For loop
#5.1 Using a for loop, simulate rolling a sixsided die multiple times (at least 20 times). Count and print the following statistics:
import random
count_6 = 0
count_1 = 0
count_two_6s = 0
previous = 0
for i in range(20):   
    roll = random.randint(1, 6)
    print("Roll", i+1, ":", roll)

    if roll == 6:
        count_6 += 1
    if roll == 1:
        count_1 += 1
    if roll == 6 and previous == 6:
        count_two_6s += 1

    previous = roll
print("\nTotal 6s:", count_6)
print("Total 1s:", count_1)
print("Two 6s in a row:", count_two_6s)

#5.2 . Imagine you are doing a workout routine, and you have to complete 100 jumping jacks. Write a program that: Asks you to perform 10 jumping jacks at a time. After each set, it asks, "Are you tired?" If you reply "yes" or "y," it should ask if you want to skip the remaining sets. If you reply "yes" or "y," it should break and print, "You completed a total of jumping jacks."
total = 100
done = 0

while done < total:
    done += 10
    print("You completed", done, "jumping jacks")

    if done == total:
        print("Congratulations! You completed the workout 🎉")
        break

    tired = input("Are you tired? (yes/no): ").lower()

    if tired in ["yes", "y"]:
        skip = input("Do you want to stop here? (yes/no): ").lower()
        if skip in ["yes", "y"]:
            print("You completed a total of", done, "jumping jacks")
            break
        else:
            print(total - done, "jumping jacks remaining")
    else:
        print(total - done, "jumping jacks remaining")
