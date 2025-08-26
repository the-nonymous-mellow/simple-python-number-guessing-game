import random

# r = random.randrange(-5, 11)
# print(r)

top_of_range = input("Type of number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print("Please type a number larger than 0 next time")
        quit()
else:
    print("Please type a number next time.")
    quit()

random_number = random.randint(0, top_of_range)
# print(random_number)

while True:
    user_guess = input("Make a quess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)

    else:
        print("Please type a number next time.")
        continue
    
    if user_guess == random_number:
        print("You got it right! (*-*)")
        break
    elif user_guess > random_number:
            print("You were above the number!")
    else:
            print("You were below the number")
        # print("Wrong!!!!! (>-<) Wrong! I SAY!!!!!")

print("You got it in", user_guess, "guesses.")