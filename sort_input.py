## ZAch Goodrich and miles werchowski
##3/27/24
#sorts and prints all numbers
def sort():
    digits=[]
    letters=[]
    mixed=[]
    while True:
        entrance=input("Enter any text or numbers:")
        
        if 'q' in entrance.lower():
            break
        #digits=[]
        if entrance.isdigit():
            digits.append(int(entrance))
        #letters=[]
        if entrance.isalpha():
            letters.append(entrance)
        #mixed=[]
        if entrance.isalnum():
            mixed.append(entrance)
        
    print("youve entered the following numbers:",digits)
    print("the sum is:",sum(digits))
    print("Youve enterd the following mixed values:",mixed)
            
            
            
    
       
def main():        
    sort() 
main()   