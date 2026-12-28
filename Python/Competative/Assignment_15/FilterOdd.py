#######################################################
#
#   Write a lambda function using filter() which 
#   accepts a list of numbers and returns a list of 
#   Odd number
#
#######################################################

Odd = lambda A : A % 2 != 0

def main():
    Value = []

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements:")
    for i in range(Size):
        i = int(input())
        Value.append(i)
    
    Result = list(filter(Odd,Value))

    print(Result)

if __name__ == "__main__":
    main()