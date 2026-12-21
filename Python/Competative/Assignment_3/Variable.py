############################################################
#
#  Display the Data type,Memory address,Size in bytes 
#  of a variable entered by user 
#
############################################################

import sys as A

No = int(input("Enter the number : "))
print(type(No))
print(id(No))
print(A.getsizeof(No))