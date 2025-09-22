##Zach Goodrich
# ET2100
# calculates grades and then returns a histogram of grades




def build_grade_list():
    gradeslist=[]
    i=0
    while(True):   
        grade_add=int(input("Enter a grade 1-100, -1 to quit: "))
        if(grade_add==-1):
            break
        else:
            while(grade_add<0 or grade_add>100):
                grade_add=int(input("Error,Enter a grade from 0-100, enter -1 to quit: ")) 
            gradeslist.append(grade_add)
    gradeslist.sort(reverse=True)
    
    #for x in gradeslist:
       # i+=1
       # print("score:",i,x,)
    return(gradeslist)
#build_grade_list()
def calc_average(gradeslist):
    avg=sum(gradeslist)/len(gradeslist)
    print("Average:",f"{avg:.2f}")

def determine_grade(x):
        if x>=90:
            return('A')
        if(x<90 and x>=80):
            return('B')
        if(x<80 and x>=70):
            return('C')
        if(x<70 and x>=60):
            return('D')
        if(x<60):
            return('F')
def get_letter_counts(gradeslist):
    let_count=[0,0,0,0,0]
    for x in gradeslist:
        
        if(x>=90):
            let_count[0]+=1 #let_count[0]+a  
        if(x<90 and x>=80):
            let_count[1]+=1 #let_count[1]+b
        if(x<80 and x>=70):
            let_count[2]+=1 #let_count[2]+c
        if(x<70 and x>=60):
            let_count[3]+=1 #let_count[3]+d
        if(x<60):
            let_count[4]+=1 #let_count[4]+f
    return(let_count)
def display_histogram(let_count):
    print("A's   :","*"*let_count[0])
    print("B's   :","*"*let_count[1])
    print("C's   :","*"*let_count[2])
    print("D's   :","*"*let_count[3])
    print("F's   :","*"*let_count[4])
    
    

    




def main():
    i=0
    gradeslist=build_grade_list()
    print("Scores","Numeric Grade","Letter Grade")
    print("="*50)
    for x in gradeslist:
        i+=1
        print("score:",i,f"{x:>5.1f}",f"{determine_grade(x):>11}")
    print("="*50)
    print(calc_average(gradeslist))
    print("Highest Score",max(gradeslist),determine_grade(max(gradeslist)))
    print("Lowest Score:",min(gradeslist),determine_grade(min(gradeslist)))
    print("Histogram:")
    let_count=get_letter_counts(gradeslist)
    print("="*50)
    display_histogram(let_count)
    print("="*50)
main()