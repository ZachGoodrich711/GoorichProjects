##Zach Goodrich 
##4/9/2025
## gives the user a quiz between english and german 

import random
def germ_ameri(germ_key):
    score=0
    for i in range(5):
        german=random.choice(list(germ_key.keys()))
        ans=(germ_key[german]).strip()
        print("The word is",german)
        user_ans=input("What is the correct translation to english\n").lower()
        if user_ans==ans:
            print("Correct!")
            score+=1
        else:
            print("Wrong!")
            print("The correct translation was",ans)
    print(f"Current grade is {score}/5")

def ameri_germ(english_key):
    score=0
    for i in range(5):
        american=random.choice(list(english_key.keys()))
        ans=(english_key[american]).strip()
        
        print("The word is",american)
        user_ans=input("What is the correct translation to german\n").lower()
        if user_ans==ans:
            print("Correct!")
            score+=1
        else:
            print("Wrong!")
            print("The correct translation was",ans)
    print(f"Current grade is {score}/5")

        


def main():
    while True:
        english_key={}
        germ_key={}
        words_file=open("ET2100/vocab hmwrk/German.txt","r")
        for line in words_file:
            line=line.strip()
            parts=line.split(",")
            english_key[parts[0]]=parts[1]
            germ_key[parts[1]]=parts[0]
        
        option=(input)("Enter 1-3\n1:German to American quiz\n2:American to German quiz\n3:quit\n")
        if option==("1"):
            germ_ameri(germ_key)
        if option==("2"):
            ameri_germ(english_key)
        if option==("3"):
            break
           
main()


    
        