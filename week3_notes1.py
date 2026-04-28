#boolean has only 2 possible values: true or false
#equal
a = 3 == 4
b = 3 == 3
print(a,b)
#not equal
c = 3 != 4
d = 3 != 3
print(c,d)
#less than
e = 3 < 4
f = 3 < 3
print(e,f)
#greater than
g = 3 > 4
h = 3 > 3
print(g,h)
#less than or equal to
i = 3 <= 4
j = 3 <= 3
print(i,j)
#greater than or equal to
k = 3 >= 4
l = 3 >= 3
print(k,l)

# = vs ==
#x=3, can print x. x==3, cannot print x. a = x==3 prints true or false.

#boolean operators and, or, not
#or: two falses results in answer false, two trues or one true and one false results in answer true.
#and: two trues results in answer true, anything else results in answer false.
#not: negation. true -> false, false -> true. Example: not 7 < 1 = 7 is not less than 1.

#selection statements: if, if-else, and if-elif-else:
'''
if <condition>:
    <block of code>
else:
    <block of code>
'''
#elif prevents code from executing multiple ifs
'''
if <condition>:
    <block of code>
elif <condition>:
    <block of code>
else:
    <block of code>
'''
#elif doesn't work in all languages, tail nesting more common
'''
if <condition>:
    <block of code>
else:
    if: <condition>:
         <block of code>
    else:
         <block of code>
'''
#also
'''
if <condition>:
    <block of code>
elif <condition>:
    <block of code>
else:
    if: <condition>:
        <block of code>
    elif: <condition>:
        <block of code>
    else:
        <block of code>
'''