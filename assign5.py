#Shopping Tax Calculator
#-----------------------
#Accepts the cart total amount
#Calculates 12% tax.
#displays the tax and final total amount 
#---------------------------------------


#Example:
#Cart = ₹2000
#Tax = ₹240
#Total = ₹2240
#-----------------------------------------


cart=float(input("Enter the Cart amount: "))
tax =cart*12/100
total =cart+tax
print("Cart =₹",cart)
print("Tax = ₹",tax)
print("total =₹",total)