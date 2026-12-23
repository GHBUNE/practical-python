# bounce.py
#
# Exercise 1.5

Max_height = 100


height = 100.000
bounce = 0
while ( height >= 0 and bounce <= 9 ) :
    height = height * 3/5 
    bounce = bounce + 1
    print( bounce , height )

bill_thickness = 0.11 * 0.001    # Meters (0.11 mm)
sears_height   = 442             # Height (meters)
num_bills      = 1
day            = 1

while num_bills * bill_thickness < sears_height:
    print(day, num_bills, num_bills * bill_thickness)
    day = days + 1
    num_bills = num_bills * 2

print('Number of days', day)
print('Number of bills', num_bills)
print('Final height', num_bills * bill_thickness)



   
