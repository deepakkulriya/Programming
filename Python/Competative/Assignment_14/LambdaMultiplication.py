########################################################
#
#   Write a lambda function which accepts two number 
#   and returns multiplication
#
########################################################

Multiplication = lambda A,B : A * B

def main():

    try:
        Value1 = int(input("Enter first number :"))
        Value2 = int(input("Enter second number :"))

        Result = Multiplication(Value1,Value2)

    except ValueError:
        print("Invalid input")

    else:
        print("Multiplication is : ",Result)

    
if __name__ == "__main__":
    main()