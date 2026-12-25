########################################################
#
#   Accept one numbers and prints reverse of that number
#
########################################################

def Reverse(No):
    Ret = []
    
    for i in range(len(No)-1,-1,-1):
        Ret.append(No[i])

    return Ret
        
def main():
    Value = list(input("Enter the number :"))

    Result = Reverse(Value)

    print(*Result)

if __name__ == "__main__":
    main()