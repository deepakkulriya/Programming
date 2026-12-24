########################################################
#
#   Accept one numbers and check whether it is divisible 
#   by 3 and 5
#
########################################################

def Divisible(No):
    if (No % 3 == 0) and (No % 5 == 0):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))
    Result = Divisible(Value)

    if Result is True:
        print("Divisble by 3 and 5")
    else:
        print("It is not Divisible by 3 and 5")
    

if __name__ == "__main__":
    main()

    