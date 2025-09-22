#Zach Goodrich 
#ET2100
# gets the price of pinball machine and how much was spent than collects sale price and sees if tou sold for a profit 



price_Acquire=float(input("How much did you get the machine for? "))# Askf for price 
parts_Price=float(input("How much were the replacment parts? ")) #ask for price of replacement parts
hours_spent=float(input("How many hours were spent on the repair? "))# ask for hours spent 
labor_cost=(hours_spent*20) #gets the cost of labro by multiplying the hourly rate 
break_even=(labor_cost+parts_Price+price_Acquire) # gives a value to break even
print("The break even value is",f"{break_even:.2f}")
sold_price=float(input("How much did you sell the machine for? "))
print(("The profit will be"),f"${sold_price-break_even:.2f}")
