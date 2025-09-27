#6. Dictionary
#6.1 Create a list of your friends' names. The list should have at least 5 names.
friends = ["Salman Khan ", "Sharukh", "Kendal", "Kylie", "zayn Malik"]
name_tuples = [(name, len(name)) for name in friends]

print("Friends' names:", friends)
print("List of tuples (name, length):", name_tuples)

#6.2.You and your partner are planning a trip, and you want to track expenses.
your_expenses = {
    "Hotel": 1400,
    "Food": 700,
    "Transportation": 400,
    "Attractions": 250,
    "Miscellaneous": 100
}
partner_expenses = {
    "Hotel": 1500,
    "Food": 900,
    "Transportation": 650,
    "Attractions": 250,
    "Miscellaneous": 150
}
your_total = sum(your_expenses.values())
partner_total = sum(partner_expenses.values())

print("Your total expenses:", your_total)
print("Partner's total expenses:", partner_total)
if your_total > partner_total:
    print("You spent more overall.")
elif partner_total > your_total:
    print(" Your partner spent more overall.")
else:
    print("Both spent the same.")
differences = {}
for category in your_expenses:
    differences[category] = abs(your_expenses[category] - partner_expenses[category])
max_category = max(differences, key=differences.get)
print("Biggest difference is in:", max_category, "=", differences[max_category])

#6. Dictionary
#6.1 Create a list of your friends' names. The list should have at least 5 names.
friends = ["Salman Khan ", "Sharukh", "Kendal", "Kylie", "zayn Malik"]
name_tuples = [(name, len(name)) for name in friends]

print("Friends' names:", friends)
print("List of tuples (name, length):", name_tuples)

#6.2.You and your partner are planning a trip, and you want to track expenses.
your_expenses = {
    "Hotel": 1400,
    "Food": 700,
    "Transportation": 400,
    "Attractions": 250,
    "Miscellaneous": 100
}
partner_expenses = {
    "Hotel": 1500,
    "Food": 900,
    "Transportation": 650,
    "Attractions": 250,
    "Miscellaneous": 150
}
your_total = sum(your_expenses.values())
partner_total = sum(partner_expenses.values())

print("Your total expenses:", your_total)
print("Partner's total expenses:", partner_total)
if your_total > partner_total:
    print("You spent more overall.")
elif partner_total > your_total:
    print(" Your partner spent more overall.")
else:
    print("Both spent the same.")
differences = {}
for category in your_expenses:
    differences[category] = abs(your_expenses[category] - partner_expenses[category])
max_category = max(differences, key=differences.get)
print("Biggest difference is in:", max_category, "=", differences[max_category])

