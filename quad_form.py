#Zach Goodrich
#ET2100
# Purpoe of this code is to use decions to make sure that the quadratic formula does not crash our code 
import math
print("Welcome to Zach's quadratic equation solver!")
print("You'll be prompted for the coefficients of the equation ax^2 + bx + c = 0.")
print("THe roots will be computed and displayed")
a=float(input("a = ? "))
b=float(input("b = ? "))
c=float(input("c = ? "))

disc=b**2-4*a*c #stores it so we can check for real/no roots 

if(disc<0):
    print("There are no roots.")
if(disc==0):
    print("There is one root and it is",f"{-b/2*(a):.1f}")
if(disc>0):
    print("There are two roots:")
    root1=(-b+(math.sqrt(disc)))/(2*a) #made root1 its own vairable so easier to format when printed, same with root 2 
    print("One is",f"{root1:.1f}")
    root2=(-b-(math.sqrt(disc)))/(2*a)
    print("The other is",f"{root2:.1f}")