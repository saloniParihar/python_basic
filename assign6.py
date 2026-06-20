#Assignment 6:Smart Coin Machiene
#Accepts the total amount.
#Calculates how mainy ₹10 coins and ₹coins will be dispensed.
#displays the result.
#Example:
# Amount =₹35
#output=₹10 x 3, ₹5 x1
#---------------------------------------------------------------

amount= int(input("Enter amount: "))
coin10 = amount//10

remaining =amount%10

coin5 = remaining//5

print("₹10 x",coin10)
print("₹5 x",coin5)

