########################################################
#
#   Accept one numbers and prints all odd till that 
#   number
#
########################################################

def Odd(No): 
    Sum = []

    for i in range(1,No+1):
        if (i % 2 != 0):
            Sum.append(i)

    return Sum

def main():
    Value = int(input("Enter the number: "))
    
    Result = Odd(Value)

    print(*Result)

if __name__ == "__main__":
    main()
