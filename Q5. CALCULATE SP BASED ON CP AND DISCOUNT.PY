# Q5.WAP TO CALCULATR  SELLING PRICE OF BOOK BASED ON COST PRICE AND DISCOUNT ?

cost = int(input("enter the cost prices: "))
discountr = int(input("enter the discount: "))

dis_amount =(discountr/100)*cost
sp =cost-dis_amount

print("selling prices of book is :",sp)
