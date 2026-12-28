#######################################################
#
#   Write a lambda function using map() which accepts
#   a list of numbers and returns a list of squares 
#   of each number
#
#######################################################

Square = lambda A : A * A

def main():
    Value = []

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements:")
    for i in range(Size):
        i = int(input())
        Value.append(i)
    
    Result = list(map(Square,Value))

    print(Result)

if __name__ == "__main__":
    main()