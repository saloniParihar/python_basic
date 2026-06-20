#Split the bill
#Accepts the total bill 
#Accepts the number of friends 
#Displays how much each person should pay


#Example:
#Total Bill=1250
#friends=5
#Each should pay=250.0
#-------------------------------------------------


bill = int(input("Enter total amount of bill: "))
friends = int(input("Enter the Number of friends: "))

share = bill/friends

print("Each Should pay: ",share)

