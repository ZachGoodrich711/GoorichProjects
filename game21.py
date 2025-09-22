import random

def roll_dice():
    roll=random.randint(1,6)+random.randint(1,6)
    
    return(roll)

def get_Y_N():
    while True:
        response=input("would you like to roll ")
        if response=='y' or 'Y':
            return response
        elif response=='n' or 'N':
            return response
        else:
            print("Error, only enter y or n")
            
def main():
    play=True
    userwin=0
    compwin=0
    tie=0
    while(play):  
        userT=0
        compT=0
        
        while(get_Y_N()=='y'):
            userRoll=roll_dice()
            compRoll=roll_dice()
            userT+=userRoll
            compT+=compRoll
            print("Your roll was:",userRoll,"Your total is:",userT)
            if userT>=21 and compT>=21:
                tie+=1
                print("Tie")
                get_Y_N()
                break
            elif userT>=21:
                userwin+=1
                print("User Wins")
                get_Y_N()
                break
            elif compT>=21:
                compwin+=1
                print("Computer wins")
                get_Y_N()
                break
        print("User - Computer - Tie:",userwin,"-",compwin,"-",tie)
        ans=input("Do you want to play again y/n: ")
        if ans=='y':
            play=True
        if ans=='n':
            play=False
        
        
main()