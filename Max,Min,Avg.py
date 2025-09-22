import random 

NumInt = int(input("How many numbers would you like? "))
Choice = input("would you like auto or manual input: ")
if(Choice == "auto"):
    i=0
    autoList=[]
    while(i<NumInt):
        autoList.append(random.randrange(-50,50))
        i+=1
        max=autoList[0]
        for x in autoList:
            if x>max:
                max=x
        min=autoList[0]
        for m in autoList:
            if m<min:
                min=m
    print(autoList)
    print("The maximum is",max,"at postion",autoList.index(max))   
    print("The minimum is",min,"at postion",autoList.index(min))
    average=sum(autoList)/len(autoList)
    print("The average is",average)
else:   
    bignum=int 
    i=0
    manList=[]
    while (i<NumInt):
        nums = int(input("input a number: "))
        manList.append(nums)
        i+=1
        max=manList[0]
        for x in manList:
            if x> max:
                max=x
        min=manList[0]
        for m in manList:
            if m<min:
                min=m  
    print(manList)
    print("The maximum is",max,"at postion",manList.index(max))
    print("The minimum is",min,"at postion",manList.index(min))
    average=sum(manList)/len(manList)
    print("The average is",average)
    