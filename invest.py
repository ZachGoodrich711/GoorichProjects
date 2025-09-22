##Zach Goodrich\
##ET2100
# calculates some investments one that includes a monthly depsoit and one that doesent 

principal=float(input("How much will you be starting off with? ")) # ask user for principal amount 
monthly_cont=float(input("How much will you contribute monthly? "))#ask user for monthly depsoit 
apr=float(input("What is your expected APR? ")) ##DO NOT USE IN FORMULA 
apr_Final=(apr/100)/12 ##apr to be used in formula 
lenght_yrs=float(input("How many years will you hold this investment? "))
t=lenght_yrs*12
fvnmc=principal*(apr_Final+1)**t
final_deposit=fvnmc+monthly_cont*(((1+apr_Final)**t-1)/apr_Final)*(apr_Final+1)
print("An initial investment of",principal, "with no monthly deposit would be worth",f"${fvnmc:.2f}","after",lenght_yrs,"years")
print("With a monthly contribution of",f"${monthly_cont:.2f}","it would be worth",f"${final_deposit:.2f}","after",lenght_yrs,"years")
