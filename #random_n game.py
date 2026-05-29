#random_n game

import random

p = True
r = str(random.randint(0,9))

while p == True:
    guess = str(input("Enter a number"))
    if guess == r:
        print("You have guessed it correctly\n the number was",r)
        break
    else:
        print("Your guess was wrong try again")
