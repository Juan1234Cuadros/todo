def func55(s):
    cuadros_molina = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            cuadros_molina += 1
    return cuadros_molina

def func56(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    juan = a
    return juan

def func57(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    david = x
    return david

