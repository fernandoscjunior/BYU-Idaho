#Use if, elif and else for conditions. The order matter so pay attention to that.

payment = float(input("Insert payment amount:"))

if payment == 24:
    print("Lá ele.")

while payment < 0:
    print("Payment can't be less than 0:")
    payment = float(input("Insert payment amount:"))


print("Thanks man, appreciate it")