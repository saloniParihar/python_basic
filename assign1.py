#Assignment1: Time Converter
#-----------------------------
#1.Accepts the total event duration in seconds as input.
#2.Calculates how many hours,minutes, and seconds it corresponds to it.
#3.Displays the output in the formate:
#Hours: x, Minutes: y, Seconds:z
#Sample input
#------------
#seconds: 3672
#-------------
#Output
#hrs:1, min:1, sec:12


seconds    =  int(input("Enter the event time duration in seconds: "))
hours      =  seconds//3600
remaining  =  seconds%3600

minutes = remaining//60
seconds = remaining%60

print("Hours:", hours)
print("Minutes:",minutes)
print("Seconds:",seconds)
  


