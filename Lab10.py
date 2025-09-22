##Zach Goodrich
##4/16/25
## Creates sets of graphs on given data 

import numpy as np
import matplotlib.pyplot as plt
def main():
    grades=open("ET2100/Lab 10/grades.txt","r")
    scatter(grades)
    histogram(grades)
    piechart(grades)
main()

def scatter(grades):
    x=[]
    y=[]
    i=1
    for line in grades:
        line=line.strip()
        y.append(line)
        x.append([i])
        i+=1
    plt.scatter(x,y)
    plt.show
def histogram(grades):
    x=[]
    for line in grades:
        line=line.strip()
        x.append[line]
    plt.hist(x)
    plt.show
def piechart(grades):
    x=[]
    for line in grades:
        line=line.strip()   
        
        x.append(line)
        x=x.sort
        
        mylabels=["A","B","C","D","F"]
    plt.pie(x,mylabels)
    plt.show
    

    
        
