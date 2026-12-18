#imports
import random
import sys

#variables
player_wins = 0
com_wins = 0
ties = 0

#game
while True:
    com_choice = random.randint(1,3)
    if com_choice == 1:
        com_choice = 'r'
    elif com_choice == 2:
        com_choice = 'p'
    else:
        com_choice = 's'
    player_choice = input('pick r, p, or s')
    print("My choice was", com_choice)

    #tie
    if player_choice == com_choice:
        print('we tied')
        ties = ties+1
    
    #player picks rock
    elif player_choice == 'r' and com_choice == 'p':
        print("I picked paper and you picked rock.")
        print("I win.")
        com_wins = com_wins +1
    elif player_choice == 'r' and com_choice == 's':
        print("I picked scissors and you picked rock.")
        print("You win.")
        player_wins = player_wins + 1
    
    #player picks paper
    elif player_choice == 'p' and com_choice == 'r':
        print("I picked rock and you picked paper.")
        print("You win.")
        player_wins = player_wins + 1
    elif player_choice == 'p' and com_choice == 's':
        print("I picked scissors and you picked paper.")
        print("I win.")
        com_wins = com_wins+1
    
    #player picks scissors
    elif player_choice == 's' and com_choice == 'r':
        print("I picked rock and you picked scissors.")
        print("I win.")
        com_wins = com_wins + 1
    elif player_choice == 's' and com_choice == 'p':
        print("I picked paper and you picked scissors.")
        print("You win.")
        player_wins = player_wins + 1
    
    #print score and ask if you want to play again
    print("You score was" , player_wins)
    print("My score was", com_wins)

    if player_wins == com_wins:
        print("Our scores are tied.")
    elif player_wins > com_wins:
        print("You are winning so far.")
    else: 
        print("I am winning so far.")
    
    again = input("Do you want to play again? (y/n) \n")
    if again == 'y':
        print('OK')
    elif again == 'n':
        print("OK.")
        if player_wins == com_wins:
            print("We tied.")
            print("thanks for playing.")
            sys.exit()
        elif player_wins > com_wins:
            print("You won!")
            print("Thanks for playing")
            sys.exit()
        else: 
            print("I won.")
            print("Thanks for playing")
            sys.exit()
