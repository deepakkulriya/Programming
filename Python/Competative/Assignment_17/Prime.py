#######################################################################
#
#   Write a program which accept one number from user and check whether
#   number is prime or not
#   Input : 5
#   Output: It is prime number
#
#######################################################################

def Prime(No):
    if No <= 1:
        return False
    
    for i in range(2,No):
        if No % i == 0:
            return False
    return True

def main():
    Value = int(input("Enter the number :"))

    Result = Prime(Value)

    if Result == True:
        print("It is prime number")
    else:
        print("It is not prime number")

if __name__ == "__main__":
    main()