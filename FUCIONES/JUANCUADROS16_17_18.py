def func16(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    cuadros = a
    return cuadros

def func17(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    molina = x
    return molina

def func18(lst):
    juan_david = []
    for x in lst:
        if x not in juan_david:
            juan_david.append(x)
    return juan_david

