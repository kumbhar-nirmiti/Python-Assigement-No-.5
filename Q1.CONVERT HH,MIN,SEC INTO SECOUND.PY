 # Q1. CONVERT THR TIME ENTERED IN HH,MIN AND SEC INTO SECOUNDS?
       # 1 HOURS  IS EQUAL TO 3600 SECOUND:
       # 1 MINETES IS EQUAL TO 60 SECOUND:

hh = int(input("enter hh :"))
min =int(input("enter min :"))
sec =int(input("enter sec :"))

TOTAL_SEC = (hh*3600)+(min*60)+sec
print("total secound is :",TOTAL_SEC)

