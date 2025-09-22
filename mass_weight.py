


mass=float(input("Enter an objects mass in kg: "))
weight=mass*9.8
if(weight>500):
    print("object weight is",f"{weight:.2f}","newtons")
    print("The object is to heavy. It weighs more than 500 newtons")
elif(weight<100)and(weight>0):
    print("object weight is",f"{weight:.2f}","newtons")
    print("The object is to light. It weighs less than 100 newtons")
elif(weight<0):
    print("mass must be greater than 0")
