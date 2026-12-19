import calculator_operation

def greeting():
    print("Welcome to Basic Calculator")


greeting()

print("1.Addition | 2.Subtration | 3.Multiplication | 4.Division ")
user = int(input("Press given (1-4) number for operation: "))

first_num = int(input("Enter first number: "))
second_num = int(input("Enter second number: "))

if user == 1:
    print("Addition = ",calculator_operation.addition_operation(first_num,second_num))

if user == 2:
    print("Subtration = ",calculator_operation.subtraction_operation(first_num,second_num))
    
if user == 3:
    print("Multiplication = ",calculator_operation.multiplication_operation(first_num,second_num))
    
if user == 4:
    print("Division = ",calculator_operation.division_operation(first_num,second_num))



