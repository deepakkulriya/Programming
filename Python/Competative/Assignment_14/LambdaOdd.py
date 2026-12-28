########################################################
#
#   Write a lambda function which accepts one number 
#   and returns true if number is odd otherwise false
#
########################################################

Even = lambda A : A % 2 != 0

def main():
    Value = int(input("Enter first number : "))

    Result = Even(Value)

    if Result == True:
        print("Number",Value,"is odd")
    else:
        print("Number",Value,"is even")

if __name__ == "__main__":
    main()