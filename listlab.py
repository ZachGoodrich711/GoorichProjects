##Zach Goodrich and Miles Werchowski
##ET2100
#learn how to manipluate lists


def build_list():
    numbers=[]
    while True:
        num=int(input("Enter a psotive number, -1 to quit: "))
        if num==-1:
            break
        elif num<0:
            print("Error, postives only!")
        else: numbers.append(num)
    return numbers

def diffrence(list1,list2):
    diff=[]
    for item in list1:
        if item not in list2:
            diff.append(item)
    #print(diff)
    return diff

def shared(list1,list2):
    both=[]
    for x in (list1):
        if x in list2:
            both.append(x)
    #print(both)
    return both

def main():
    print("Enter list 1:")
    list1=build_list()
    print("Found Max:",max(list1))
    print("Found Min:",min(list1))
    print("Enter list 2:")
    list2=build_list()
    print("Found Max:",max(list2))
    print("Found Min:",min(list2))
    print("In list 1 but not in list 2",diffrence(list1,list2))
    print("in list 2 but not in list 1",diffrence(list2,list1))
    print("In both lists",shared(list1,list2))
main()