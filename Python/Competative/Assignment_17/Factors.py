#######################################################################
#
#   Write a program which accept one number from user and return 
#   addition of its factors.
#   Input : 12
#   Output: 16              (1+2+3+4+6)
#
#######################################################################

def Factor(No):
    Ans = 0

    for i in range(1,No):
        if No % i == 0:
            Ans = Ans + i

    return Ans

def main():
    Value = int(input("Enter the number :"))

    Result = Factor(Value)

    print("Addition of factors of",Value,"is :",Result)

if __name__ == "__main__":
    main()