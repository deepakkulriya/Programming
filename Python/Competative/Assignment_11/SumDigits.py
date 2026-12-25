########################################################
#
#   Accept one numbers and prints sum of digits
#
########################################################

def SumDigits(No):
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum

def main():
    Value = int(input("Enter the number :"))

    Result = SumDigits(Value)

    print(Result)

if __name__ == "__main__":
    main()