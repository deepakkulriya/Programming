########################################################
#
#   Accept one numbers and prints that many numbers 
#   starting from 1
#
########################################################

def Sequnce(No):
    Ans = []

    for i in range(1,No+1):
        Ans.append(i)

    return Ans

def main():
    Value = int(input("Enter the number :"))
    
    Result = Sequnce(Value)

    print(*Result)
    
if __name__ == "__main__":
    main()
