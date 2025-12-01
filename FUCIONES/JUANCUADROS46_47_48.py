def func46(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    juan_david = a
    return juan_david

def func47(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    david_cuadros = x
    return david_cuadros

def func48(lst):
    cuadros_molina = []
    for x in lst:
        if x not in cuadros_molina:
            cuadros_molina.append(x)
    return cuadros_molina

