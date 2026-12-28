########################################################
#
#   Write a lambda function which accepts two number 
#   and returns maximum number
#
########################################################

Maximum = lambda A,B : A > B

def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))

    Result = Maximum(Value1,Value2)

    if Result == True:
        print("Maximum number is :",Value1)
    else:
        print("Maximum number is :",Value2)

if __name__ == "__main__":
    main()