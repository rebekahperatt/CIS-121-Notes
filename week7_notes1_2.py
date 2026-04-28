'''
z = "hello world"
def add_three_1(x):
    y = x + 3
    z = "apple"
    print(z)
    return y

var0 = 7
var1 = add_three_1(var0)
print(z)
'''
#it will print both z

#never use global variables

#once the function is completed, the local namespace is destroyed. This is done through a process called garbage collection.
#when we import the math module using import math, python creates a new namespace with a variable reference ("math") from the main namespace.

def add_three(x):
    y = x + 3
    return y