#Q6. WAP TO CALCULATE TOTAL SALAREY OF EMPLOYEE BASED ON BASIC ?
     # DA=10% OF BASIC:
     # TA=12% OF BASIC:
     # HRA=15%OF BAISC :

basic =int(input("enter the basic salary:"))

da = 0.10 * basic
ta = 0.12 * basic
hra = 0.15 * basic

total_salary = basic + da + ta + hra

print("da",da)
print("ta",ta)
print("hra",hra)
print("total_salary:",total_salary)

