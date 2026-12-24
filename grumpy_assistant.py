import sys
import time
import colorama
from colorama import Fore, Back, Style, init

init(autoreset=False)
correct = 0

input('** You are in ELA class **')
input("** Everyone is working on homework silently, but you have a question that you can't figure out**")
input("** While everyone works, you get up and walk towards the teacher's desk **")
input("** But as you approach the desk, the teacher's pet blocks your path. **")
input("** He says:")
print(Fore.GREEN + "You want to see the teacher?")
print( "Well only smart people can see the teacher. ")
print('Are you smart? (yes/no)')
smart = input(Fore.WHITE + ">>>")
if smart.upper() == 'YES' or smart.upper() == 'YES.':
    print(Fore. GREEN + "Well let's find out.")
elif smart.upper() == 'NO' or smart.upper() == 'NO.':
    print(Fore.GREEN + "Well too bad too sad.")
    print( "If you're not smart, you're not worthy to see the teacher. Buh-bye!")
    sys.exit()
else:
    print(Fore.GREEN + "What did you just say? I couldn't understand that. You're clearly not smart enough to see the teacher.")
    sys.exit()

print()
print(Fore.GREEN + "If you can anser my questions, then you can see the teacher.")
print("Are you ready? I don't care. Here's your first question:")
print("Since this is an English class, I'll give you some English questions.")
print()
print("What are action words called?")
Q1_ans = input(Fore.WHITE + "Q1 >>>")
if Q1_ans.upper() == 'VERBS':
    print(Fore.GREEN + "That's correct...")
    print("You are officially smarter than a 3rd grader. Congrats.")
    print("Of course, I learnt this in kindergarten... but whatever.")
    print("Not everyone can be as smart as me.")
    print("Anyway, this was just a warmup.")
    correct = 1
elif Q1_ans.upper() == 'VERB':
    print(Fore.GREEN + "Hmmm... you didn't make it plural... but I'll let it slide this time.")
    print("You are officially smarter than a 3rd grader. Congrats.")
    print("Of course, I learnt this in kindergarten... but whatever.")
    print("Not everyone can be as smart as me.")
    print("Anyway, this was just a warmup.")
    correct = 1
elif Q1_ans.upper() == 'VERBS.':
    print(Fore.GREEN + "That's correct...")
    print("And you used proper punctuation. Good.")
    print("Congratulations, you are smarter than a 3rd grader.")
    print("Of course, I learnt this in kindergarten.")
    print("But whatever. Not everyone can be as smart as me.")
    print("Anyway, this was just a warmup.")
    correct =1
elif Q1_ans.upper() == 'VERB.':
    print(Fore. GREEN + "Congratulations. You are smarter than a 3rd grader.")
    print("You even used proper puntuation...")
    print("But make it plural next time!")
    print("I knew this when I was in kindergarten... But, not everyone can be as smart as me. It's OK.")
    print("Anyway, this was just a warmup.")
    correct =1
else:
    print("What?")
    print("That's incorect. How did you get this wrong?")
    print("This was barely a 3rd grade question!")
    print("Your chances of seeing the teacher are getting lower and lower...")
    print("Anyway, this was just a warmup... let's move on.")

print('You got', correct, 'answers correct.')
print()
print("Let's move on to the second question.")
print("Warmup's over. now actual questions.")
Q2_ans = input("Capitalize this sentence properly: 'during the holidays, sarayu and i are going to india.")
if Q2_ans.upper() == 'DURING THE HOLDAYS, SARAYU AND I ARE GOING TO INDIA.':
    print("You can't even type the sentence properly!")
    print("You lose the question immediately.")
    correct = correct
else: 
    if Q2_ans == 'During the holidays, Sarayu and I are going to India.':
        print("That is correct...")
        print("But I'll definitly get you with the next question!!")
        correct = correct+1
    else: 
        print("No! Don't you even know that the correct answer is:")
        print("'During the holidays, Sarayu and I are going to India.'")
        correct = correct
    if Q2_ans.istitle():
        print()
    else: 
        print("You didn't even capitalize the first word of the sentence!")
        correct = correct
print("You have", correct, 'questions correct so far.')
if correct == 1:
    print("It's not looking that good for you....")
elif correct == 0:
    print("There's no way you're going to meet the teacher at this rate. But fine, let's move on anyway.")
else:
    print("I'm surprised that you got all of them correct so far. Maybe you're not actually as stupid as you look.")

print("Ok let's move on to the next question.")
print()
print("This is the last question.")
print("Give me a sentence that has the word 'wise' exactly in the middle.")
Q3 = input(">>")


Q3_words = Q3.split()
if len(Q3_words)%2 == 0:
    print("That sentence has an even number of words!")
    print("Maybe you really are as stupid as you look.")
    correct = correct
elif len(Q3_words)%2 != 0:
    Q3_mid = len(Q3_words)//2
    Q3_mid_word = Q3_words[Q3_mid]
    if Q3_mid_word == 'wise':
        print("Fine, you got this one right.")
        print("Good job, I guess.")
        correct = correct + 1
    else:
        print("That's incorrect!")
        print("The word in the middle of your sentence was", Q3_mid_word)
        print("Can't you count?")
    
print("Ok, you got", correct, "answers correct.")
if correct == 0:
    print("How do you miss every single question?")
    print("There's no way you're seeing the teacher. Go back to your seat!")
    sys.exit()
elif correct == 1:
    print("There's no way you can see the teacher with just one point! Go back to your seat.")
    sys.exit()
elif correct == 2:
    print("Hmm... you got a question wrong... but fine, I'll let you see the teacher.")
else:
    print("You got all the questions right. I'm surprised. You're not as stupid as you look.")
    print("I'll let you see the teacher.")

print("You have 4 options.")
while True:
    print("You can either see the teacher in A) the morning before school, B) Lunchtime, C) during your class period, or D) after school.")
    timing = input("When do you want to see her? (A/B/C/D)")
    if timing == 'A':
        if correct == 2:
            print("No, you only got two points! ")
            print("The teacher doesn't want to see your face first thing in the morning. Pick a different time.")    
        else:
            print("Ok. I'll tell the teacher. Now you go back to your seat!")
            sys.exit()
    
    elif timing == 'B':
        if correct == 2:
            print("The teacher doesn't want to see your face while she's eating lunch! Pick a different time.")
        else:
            print("Ok. I'll tell the teacher. Now you go back to your seat!")
            sys.exit()
    
    elif timing == 'C':
        print("Ok. Come back tommorow during class. I'll go tell the teacher.")
        print("Now you go work! Go back to your seat!")
        sys.exit()
    
    elif timing == 'D':
        if correct == 2:
            print("The teacher doesn't want to see your face after school!")
            print("Don't waste her time.")
            print("Pick a different time.")
        else:
            print("Ok, I'll go tell the teacher. Now go back to your seat!")
            sys.exit()