########################################################
#
#   Accept one number and check whether it is perfect
#   number or not
#
########################################################

def CheckPerfect(No):
    Sum = 0

    if No <= 1:
        return False

    for i in range(1,(No // 2)+1):
        if No % i == 0:
            Sum = Sum + i

    return Sum

def main():
    Value = int(input("Enter the number : "))

    Result = CheckPerfect(Value)

    if Result == Value:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()
