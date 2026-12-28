########################################################
#
#   Write a lambda function which accepts one number 
#   and returns square of that number
#
########################################################

Square = lambda A : A * A

def main():
    Value = int(input("Enter the number :"))

    Result = Square(Value)

    print("Square of",Value,"is :",Result)

if __name__ == "__main__":
    main()