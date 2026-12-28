#######################################################
#
#   Write a lambda function using reduce() which 
#   accepts a list of numbers and returns the addition
#   of all elements
#
#######################################################

from functools import reduce

Addition = lambda A,B : A + B

def main():
    Value = []

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements:")
    for i in range(Size):
        i = int(input())
        Value.append(i)
    
    Result = reduce(Addition,Value)

    print("Addition of all elements is : ",Result)

if __name__ == "__main__":
    main()