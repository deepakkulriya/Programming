########################################################
#
#   Accept one number and print binary equivalent
#
########################################################

def BinaryEquivalent(No):
   Binary = bin(No)[2:]         # [2:] is slicing the 0b before the binary
   return Binary

def main():
    Value = int(input("Enter the number : "))

    Result = BinaryEquivalent(Value)

    print(Result)


if __name__ == "__main__":
    main()
