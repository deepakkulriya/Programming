########################################################
#
#   Accept one numbers and checks wheter it is 
#   palindrome or not
#
########################################################

def Palindrome(No):
    Ret = []

    for i in range(len(No)-1,-1,-1):
        Ret.append(No[i])

    return Ret

        
def main():
    Value = list(input("Enter the number :"))

    Result = Palindrome(Value)

    if Value == Result:
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()