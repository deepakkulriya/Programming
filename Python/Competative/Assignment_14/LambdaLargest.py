########################################################
#
#   Write a lambda function which accepts three number 
#   and returns largest number
#
########################################################

Largest = lambda A,B,C : A if A > B and A > C else (B if B > C else C)

def main():

    try:
        Value1 = int(input("Enter first number :"))
        Value2 = int(input("Enter second number :"))
        Value3 = int(input("Enter third number :"))

        Result = Largest(Value1,Value2,Value3)

    except ValueError:
        print("Invalid input")

    else:
        print("Largest number is : ",Result)

    
if __name__ == "__main__":
    main()