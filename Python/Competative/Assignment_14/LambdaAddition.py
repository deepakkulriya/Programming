########################################################
#
#   Write a lambda function which accepts two number 
#   and returns addition
#
########################################################

Addition = lambda A,B : A + B

def main():

    try:
        Value1 = int(input("Enter first number :"))
        Value2 = int(input("Enter second number :"))

        Result = Addition(Value1,Value2)

    except ValueError:
        print("Invalid input")

    else:
        print("Addition is : ",Result)

    
if __name__ == "__main__":
    main()