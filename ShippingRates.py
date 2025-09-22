length=float(input("Enter the length of the box in inches:"))
width=float(input("Enter the width of the box in inches:"))
height=float(input("Enter the height of the box in inches:"))
pounds=float(input("Enter the weight of the box in pounds:"))
volume=length*width*height
if(pounds<=2):
    rate1=1.50*pounds
    if(volume>14000):
        rate1+=5
        print(f"${rate1:.2f}")
    else:
        print(f"${rate1:.2f}")
elif(pounds>2)and(pounds<=6):
    rate2=3.00*pounds
    if(volume>14000):
        rate2+=5
        print(f"${rate2:.2f}")
    else:    
        print(f"${rate2:.2f}")
elif(pounds>6)and(pounds<=10):
        rate3=4.00*pounds
        if(volume>14000):
            rate3+=5
            print(f"${rate3:.2f}")
        else:
            print(f"${rate3:.2f}")
            
        
elif(pounds>10):
    rate4=pounds*4.75
    if(volume>14000):
            rate4+=5
            print(f"${rate4:.2f}")
    else:
        print(f"${rate4:.2f}")
            
        

    