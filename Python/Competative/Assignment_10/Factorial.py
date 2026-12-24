########################################################
#
#   Accept one numbers and prints factorial of that No.
#
########################################################

def Factorial(No): 
    Sum = 1
    for i in range(1,No+1):
        Sum = Sum * i

    return Sum

def main():
    Value = int(input("Enter the number: "))
    
    Result = Factorial(Value)

    print(Result)

if __name__ == "__main__":
    main()
