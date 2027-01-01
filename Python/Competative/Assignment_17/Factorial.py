#######################################################################
#
#   Write a program which accept one number from user and return its 
#   factorial.
#   Input : 5
#   Output: 120
#
#######################################################################

def Factorial(No):
    Ans=1
    for i in range(1,No+1):
        Ans = Ans * i
    return Ans

def main():
    Value = int(input("Enter the number :"))

    Result = Factorial(Value)

    print("Factorial of",Value,"is :",Result)

if __name__ == "__main__":
    main()