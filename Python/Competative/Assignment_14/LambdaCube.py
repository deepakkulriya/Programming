########################################################
#
#   Write a lambda function which accepts one number 
#   and returns cube of that number
#
########################################################

Cube = lambda A : A * A * A

def main():
    Value = int(input("Enter the number :"))

    Result = Cube(Value)

    print("Cube of",Value,"is :",Result)

if __name__ == "__main__":
    main()