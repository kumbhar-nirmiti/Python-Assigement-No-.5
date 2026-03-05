#Q10. WAP TO REVERSE THE 3 DIGIT NUMBER?

num= int(input("enter the 3 DIGIT number:"))
reversed_num = 0
while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num //= 10

print("reversed_num:",reversed_num)
