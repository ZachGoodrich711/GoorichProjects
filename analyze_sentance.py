##Zach Goodrich
##03/27/24
##Analyze a sentacne and return 
## function to anlyze the sentace 
def anlyze():
    while True:
        sentance=input("Enter your sentance to be analyzed: ")
        
        
        word_count=0
        words=sentance.split()
        for i in words:
            word_count+=1
        print("The number of words is",word_count)
        length=[]
        for i in words:
            length.append(len(i))
        avg=sum(length)/word_count   
        print(f"The sentance contains {word_count} words with and average length of {avg:.2f}")
        if 'quit' in sentance.lower():
            break
def main():
    anlyze()
main()
        