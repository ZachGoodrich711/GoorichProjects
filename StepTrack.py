
stepList=[]
while quit:
    print("Please pick from the following options")
    print("1)	Add a day's steps")
    print("2)	Display the step history")
    print("3)	Determine number of ACTIVE days")
    print("4)	Determine the total number of steps taken")
    print("5)	Determine the average number of steps taken")
    print("0)	Quit")
    choice= int(input("Your choice: "))
    if choice == 1:
        days=int(input("How many days would you like to add? "))
        def addSteps(days):
            i=0
            while i<days:
                steps=int(input("Number of steps for day "))
                stepList.append(steps)
                i+=1
            print(stepList)
        addSteps(days)
    elif choice==2:
        def displayHistory():
            i=0
            z=1
            for i in stepList:
                print("Day",z,i,"steps")
                z+=1
            print(stepList)
        displayHistory()
    elif choice==3:
        def activeDay():
            d=0
            limit=int(input("How many steps is an active day? "))
            for w in stepList: 
                if w>limit:
                    print("Day",d,"was active with:",w,"steps")
                d+=1
            print("You had a total of",d-1,"active days")
                
        activeDay() 
            
    elif choice==4:
        def totalSteps():
            sumStep=sum(stepList)
            print(sumStep,"Total steps walked")
        totalSteps()
    elif choice==5:
        def averageSteps():
            print(sum(stepList)/len(stepList), "averge steps per day")
        averageSteps()
    elif choice==0:
        quit=False