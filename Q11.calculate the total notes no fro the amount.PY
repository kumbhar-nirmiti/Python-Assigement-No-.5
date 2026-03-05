# Q.11.WAP TO ACCEPT AN INTEGER AMOUNT FROM USER AND TELL MINIMUM  NUMBER OF NOTES NEDED FOR REPRESTING THAT AMOUNTS ?

amount = int(input("enter amount:"))     # user denar  total amount

n500= amount//500
r_amount= amount%500  #500rs

n200= amount//200
r_amount= amount%200   #200rs

n100= amount//100
r_amount= amount%100    #100rs

n50= amount//50
r_amount= amount%50      #50rs

n20= amount//20
r_amount= amount%20      #20rs

n10= amount//10
r_amount= amount%10      #10rs

print("notes amount:",amount)          # user ni dile li totall amount yenar
                                       # aani khali ty amount made kontya kiti notes ahty ty print honar 

print("total notes of 500:",n500)
print("total notes of 200:",n200)
print("total notes of 100:",n100)
print("total notes of 50:",n50)
print("total notes of 20:",n20)
print("total notes of 10:",n10)

