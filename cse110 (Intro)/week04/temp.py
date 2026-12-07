#guessing verification
    for index in range(secret_letter):
        letter = secret[index]
        #letter é a letra e index a posição

        for index2 in range(letter_number):
            letter2 = guess[index2]
            
            if letter2 == letter and index2 == index:
                print(letter2.upper(), end=" ")
                break

            if letter2 == letter and index2 != index:
                print(letter2)

    print("Your hint is", end=" ")
    for i in secret:
        print("_ ", end="")


