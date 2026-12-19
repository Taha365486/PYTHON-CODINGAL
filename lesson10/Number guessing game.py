secret = 34
attempts = 5
won = True

print("########## WELCOME TO NUMBER GUESSING GAME ###########")
print("Guess a number between 1 and 50.")
print("You have 5 attempts.")

while attempts > 0:
    guess = int(input("Enter your guess:"))
    if guess == secret:
        print("CONGRATULATIONS YOU WON!")
        won = True
        break
    elif guess < secret:
        print("TOO LOW!")

        if secret - guess <= 5:
            print("FAR!")
        elif secret - guess <= 10:
            print("LESS!")
        elif secret - guess <= 20:
            print("VERY FAR!")
        else:
            print("VERY VERY FAR!")
    else:
        print("TOO HIGH!")

        if secret - guess <= 5:
            print("FAR!")
        elif secret - guess <= 10:
            print("LESS!")
        elif secret - guess <= 20:
            print("VERY FAR!")
        else:
            print("FAR AWAY!")

    attempts -= 1

    if attempts > 0 and not won:
        for i in range(attempts):
            print("GOOD", end=" ")
        print()

if not won:
    print("GAME OVER! the secret number was, secret")