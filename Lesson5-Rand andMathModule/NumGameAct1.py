import random
playing=True
number=str(random.randint(10,20))

print("I will generate a number from 0 to 9 and you have to guess the number one digit at a time")
print("the game ends when u get 1 here!")

while playing:
    guess=input("give me ur best guess!\n")
    if number==guess:
        print("You win the game")
        print("the number was:",number)
        break
    else:
        print("your guess isnt quiet right, tru=y again\n")