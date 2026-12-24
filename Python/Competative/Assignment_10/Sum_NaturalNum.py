########################################################
#
#   Accept one numbers and prints sum of first N 
#   natural number
#
########################################################

def Summation(No):
    Sum = 0

    for i in range(1,No+1):
        Sum = Sum + i

    return Sum

def main():
    Value = int(input("Enter the natural number: "))

    if Value <= 0:
        print("Invalid natural number")
    
    Result = Summation(Value)

    print(Result)

if __name__ == "__main__":
    main()
