########################################################
#
#   Write a lambda function which accepts one number 
#   and returns true if divisible by 5
#
########################################################

Divisible = lambda A : A % 5 == 0

def main():
    Value = int(input("Enter first number : "))

    Result = Divisible(Value)

    if Result == True:
        print("Number",Value,"is divisible by 5")
    else:
        print("Number",Value,"is not divisible by 5")

if __name__ == "__main__":
    main()