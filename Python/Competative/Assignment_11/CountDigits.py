########################################################
#
#   Accept one numbers and prints count of digits in 
#   that number
#
########################################################

def CountDigits(No):
    Count = 0

    for i in No:
        Count = Count + 1

    return Count

def main():
    Value = list(input("Enter the number :"))

    Result = CountDigits(Value)

    print(Result)

if __name__ == "__main__":
    main()