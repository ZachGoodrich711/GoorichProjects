change=int(input("How much change should we dispense? "))
#quarters
quarters=change//25
change= change%25
#dimes
dimes=change//10
change=change%10
#nickles
nickles=change//5
change=change%5
#pennies
pennies=change//1
change=change%1
print(f"{quarters:.0f}","Quarters")
print(f"{dimes:.0f}","Dimes")
print(f"{nickles:.0f}","Nickles")
print(f"{pennies:.0f}","Pennies")
