##Zach Goodrich and Miles Werchowski
## 2/06/25
## Collects a summary of grades and then gives out the average and and letter grades and min and max 



i=0
total=0
a=0
b=0
c=0
d=0
f=0
#grade=int(input("Enter a grade from 0-100, enter -1 to quit: "))
#maxNum=grade
#lowNum=grade
while True:
    grade=int(input("Enter a grade from 0-100, enter -1 to quit: "))
    if(grade==-1):
        break
    else:
        maxNum=grade
        lowNum=grade
        while(grade<0 or grade>100):
            grade=int(input("Error,Enter a grade from 0-100, enter -1 to quit: ")) 
        if(grade>=90):
            a+=1
        if(grade<90 and grade>=80):
            b+=1
        if(grade<80 and grade>=70):
            c+=1
        if(grade<70 and grade>=60):
            d+=1
        if(grade<60):
            f+=1
        
        if(grade>maxNum):
            maxNum=grade 
        
        if(grade<lowNum):
            lowNum=grade
    
    i+=1
    total=grade+total
    avg=total/i
print("The number of grades that were entered",i)   
print("the avergae of the grades is:", f"{avg:.2f}" )  
print("Max of grades entered:",maxNum)
print("min of grades entered:",lowNum) 
print("Letter Grade counts:")
print("A's:",a)
print("B's:",b)
print("C's:",c)
print("D's:",d)
print("F's:",f)


