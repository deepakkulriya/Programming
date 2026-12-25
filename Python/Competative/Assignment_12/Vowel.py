########################################################
#
#   Accept one character and checks wheter it is 
#   vowel or consonant
#
########################################################

def Vowel(No):

    if len(No) == 1 and No.lower() in "aeiou":
        return True
    else:
        return False

def main():
    Value = input("Enter the character :")

    Result = Vowel(Value)

    if Result == True :
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()
