fav_letter = input("What is your favorite letter? ")
word = "commitment"

for l in word:
    if l == fav_letter:
        lm = "_"
        print(lm, end="")
    else:
        print(l, end="")

print("\n")