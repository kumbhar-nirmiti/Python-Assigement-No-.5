# Q.3 CONVERT DISTANC GIVEN IN FEET ANF INCHES INTO METER AND CENTIMETER?
       # 1 feet = 0.3048 meter:
       # 1 inche = 0.0254 centimeters:


feet = int(input("enter the feet:"))
inches =int(input("enter the inches:"))

total_meter =(feet*0.3048) + (inches*0.0254)
meter =int(total_meter)
centimeter =(total_meter -meter)*100
print("meter",meter,"centimeter",centimeter)