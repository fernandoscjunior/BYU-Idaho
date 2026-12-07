grade = float(input("What is your grade percentage? "))
letter = ""

if grade >= 90:
    letter = "A"

elif grade >= 80:
    letter = "B"

elif grade >= 70:
    letter = "C"

elif grade >= 60:
    letter = "D"

elif grade < 60:
    letter = "F"

else:
    print("I didn't understand, please rerun the program and insert a different value.")

print(f"Your grade is {letter}")

if grade >= 70:
    print("You are aproved! Congratulations.")

else:
    print("I'm sorry, you are not aproved. Keep working and try again.")