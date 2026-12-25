########################################################
#
#   Accept one numbers and prints all even till that 
#   number
#
########################################################

def Even(No): 
    Sum = []

    for i in range(1,No+1):
        if (i % 2 == 0):
            Sum.append(i)

    return Sum

def main():
    Value = int(input("Enter the number: "))
    
    Result = Even(Value)

    print(*Result)

if __name__ == "__main__":
    main()
