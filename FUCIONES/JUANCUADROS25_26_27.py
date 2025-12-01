def func25(s):
    juan_david = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            juan_david += 1
    return juan_david

def func26(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    david_cuadros = a
    return david_cuadros

def func27(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    cuadros_molina = x
    return cuadros_molina

