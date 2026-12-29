#######################################################
#
#   Write a lambda function using reduce() which 
#   accepts a list of numbers and returns the maximum
#   element
#
#######################################################

from functools import reduce

Maximum = lambda A,B : A if A > B else B

def main():
    Value = []

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements:")
    for i in range(Size):
        i = int(input())
        Value.append(i)
    
    Result = reduce(Maximum,Value)

    print("Maximum element is : ",Result)

if __name__ == "__main__":
    main()