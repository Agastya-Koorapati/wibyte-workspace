# There is a mistake if you type 'h' in the second section of the game. 
# fix this later. I'm too tired now.
#I think it is a difference with the starting number in the 'difference' variable being '50'. 

import random
import time
import sys


COM_NUM = random.randint(1,100)
input("Let's play a number game!")
print("I will think of a number.")
time.sleep(.2)
print('.')
time.sleep(.1)
print('..')
time.sleep(.1)
print('...')
time.sleep(.2)
input("I have thought of a number!")
time.sleep(.2)
print("Now you try to guess my number.")
player_guess = 0
player_tries = 0
while player_guess != COM_NUM:
    player_guess = int(input("Guess my number, then press enter.")) 
    if player_guess > COM_NUM: 
        print("That's too high.")
        player_tries = player_tries+1
    elif player_guess < COM_NUM:
        print("That's too low.")
        player_tries = player_tries + 1
    elif player_guess == COM_NUM:
        print("That's right!")
        player_tries = player_tries +1
        print("You took", player_tries,"tries")
        print("My number was", COM_NUM)
        break
    else: 
        print("please enter an integer, 0-100")

#COM_NUM,  player_guess, player_tries
# player_num, com_guess, com_tries, difference, feedback

print("You win!")
time.sleep(.2)
print("Now it's my turn. ")

print("You guess a number, then press enter when you're ready.")
input("don't tell me the number!")

print("Let's see if I can guess your numbers in less tries than it took you to guess mine.")
print("When I tell you my guess, tell me if it is lower or higher (l/h) than your number, or if it is correct (type 'correct')")
print("I guess...")
print(".")
time.sleep(.1)
print("..")
time.sleep(.1)
print("...")
time.sleep(.1)
com_guess = 0
difference = 50
feedback = ''
com_tries = 0

while feedback != 'correct':
    com_guess = com_guess + difference
    print("My guess is", com_guess)
    feedback = input("Was my guess lower, higher, or correct? (l/h/correct)")
    if feedback == 'l':
        print("Ok.")
        com_tries = com_tries +1
        if difference < 4:
            difference = 1
        else:
            difference = difference//2
    elif feedback == 'h':
        print("Ok.")
        com_tries = com_tries + 1
        if difference <4: 
            difference = -1
        else: 
            difference = -1 * (difference//2)
    elif feedback == 'correct':
        print("YAY!")
        com_tries = com_tries+1
        print("It took me", com_tries, "tries to guess that your number was", com_guess)
        if com_tries == player_tries:
            print("We tied! We both took the same number of tries to guess each others numbers.")
        elif com_tries < player_tries:
            print("Your score was", player_tries)
            print("My score was", com_tries)
            print("That means I took less tries to guess! YAY!")
        elif com_tries > player_tries:
            print("Your score was", player_tries)
            print("My score was", com_tries)
            print("That means You took less tries. You win!")
        break

