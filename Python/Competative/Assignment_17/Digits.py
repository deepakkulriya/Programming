#######################################################################
#
#   Write a program which accept one number from user and return 
#   number of digits in that number.
#   Input : 5187934
#   Output: 7
#
#######################################################################

def CountDigit(No):
    Count = 0

    if No == 0:
        return 1
    
    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():
    Value = int(input("Enter the number :"))

    Result = CountDigit(Value)

    print("Number of digits in the number are :",Result)

if __name__ == "__main__":
    main()