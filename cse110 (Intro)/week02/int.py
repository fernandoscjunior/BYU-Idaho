age = int(input("What's your age? "))
eggs = int(input("How many egg cartons do you have? "))
cookies = int(input("How many cookies do you have? "))
people = int(input("How many people are there? \n"))

birthday = age + 1
cartons = eggs * 12
party = cookies / people

print(f"On your next birthday you will be {birthday}!")
print(f"You have {cartons} eggs.")
print(f"Each person may have {party} cookies.")