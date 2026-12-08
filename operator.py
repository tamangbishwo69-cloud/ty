## Arthimetic operators
a = 10
b = 5
sum_result = a + b
print("Sum:", sum_result)
difference_result = a - b
print("Difference:", difference_result)
product_result = a * b
print("Product:", product_result)
division_result = a / b
print("Division:", division_result)
modulus_result = a % b
print("Modulus:", modulus_result)

## Rational operators
if a > b:
    print("a is greater than b")    
else:
    print("a is not greater than b")
    
if a < b:
    print("a is less than b")
else:
    print("a is not less than b")

if a == b:
    print("a is equal to b")  
else:
    print("a is not equal to b")

if a != b:
    print("a is not equal to b")
else:
    print("a is equal to b")

##logical operators
if a < 11 and b > 4:
    result = True

if a < 11 or b > 6:
    result = True

if not(a < 11 and b > 4):
    result = False