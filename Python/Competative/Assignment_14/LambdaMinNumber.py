########################################################
#
#   Write a lambda function which accepts two number 
#   and returns minimum number
#
########################################################

Mininum = lambda A,B : A > B

def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))

    Result = Mininum(Value1,Value2)

    if Result == True:
        print("Minimum number is :",Value2)
    else:
        print("Minimum number is :",Value1)

if __name__ == "__main__":
    main()