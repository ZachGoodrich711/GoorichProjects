laps_ran=float(input("How many laps did you run? "))
mins_ran=int(input("How many minutes did you run? "))
secs_ran=int(input("How many seconds did you run? "))
hours_ran=(mins_ran*60+secs_ran)/3600
dist_miles=laps_ran*0.25
ave_spd=dist_miles/hours_ran
print( "You had an average speed of",f"{ave_spd:.1f}""mph!") 