########################################################
#
#   Accept one numbers and check wheter it is prime or
#   not
#
########################################################

def CheckPrime(No):
    if No <= 1:
        return False
    
    for i in range(2,No):
        if No % i == 0:
            return False
    return True


def main():
    Value = int(input("Enter the number :"))

    Result = CheckPrime(Value)

    if Result == True:
        print("Prime Number")
    else:
        print("Not Prime Number")

if __name__ == "__main__":
    main()