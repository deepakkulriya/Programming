########################################################
#
#   Accept one number and print its factors
#
########################################################

def Factor(No):
    Ans = []

    for i in range(1,No+1):
        if No % i == 0:
            Ans.append(i)

    return Ans

def main():
    Value = int(input("Enter the Number :"))

    Result = Factor(Value)

    print(*Result)

if __name__ == "__main__":
    main()
