import random
number=random.randint(1,100)
attempts=0
print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100")
while True:
    num=int(input('Enter a number:'))
    attempts+=1
    if num<number:
        print('Too low! Try again.')
    elif num>number:
        print("Too High! Try again.")
    else:
        print("Congratulations. You guessed the right number.")
        print("Your number of attempts are:",attempts)
        break