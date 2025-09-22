import random

i=0
player=0
comp=0
play=True#allows game to start
while(play):
    number= random.randint(1,100)#generates random number 
    while(i<10):
        if(i==9):## gives the computer a point when user runs out of guess
            comp+=1
        guess=int(input("Guess a number between 1-100:"))
        while(guess<1 or guess>100): # basic check to make sure number is valid 
            guess=int(input("Guess a number between 1-100:"))
        if guess<number:
            print("To low!")
            i+=1
        elif(guess>number):
            print("To high!")
            i+=1
        if(guess==number):# adds point to user score and annouce winner 
            print("Winner!")
            player+=1
            break
            i+=1
        
        
    #comp+=1-player
    choice=(input("Do you want to play again y/n:"))
    print("Current score - User",player,"Computer",comp)
    if(choice=="y"):#allows program to restart by setting i to 0 
        i=0
    if(choice=="n"):
        
        play=False# quits the program 