#######################################################
#
#   Write a lambda function using filter() which 
#   accepts a list of strings and returns a list of 
#   strings having length greater than 5
#
#######################################################

String = lambda A : len(A) > 5

def main():
    Value = []

    Size = int(input("Enter the number of strings :"))

    print("Enter the string:")
    for i in range(Size):
        i = input()
        Value.append(i)
    
    Result = list(filter(String,Value))

    print(Result)

if __name__ == "__main__":
    main()