########################################################
#
#   Accept one numbers and prints multiplication table
#
########################################################

def Table(No):
    Ans = []

    for j in range(1,11):
        i = No * j
        Ans.append(i)
    return Ans

def main():
    Value = int(input("Enter the number: "))

    Result = Table(Value)

    print(*Result)    # '*' removes the sq brackets of list

if __name__ == "__main__":
    main()


# for simplicity we can use this loop directly
#
#   for i in range(1, 11):
#        print(No * i ,end =" ")