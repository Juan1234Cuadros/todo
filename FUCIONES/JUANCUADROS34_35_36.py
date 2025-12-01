def func34(n):
    cuadros_molina = 1
    i = 1
    while i<=n:
        cuadros_molina *= i
        i += 1
    return cuadros_molina

def func35(s):
    juan = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            juan += 1
    return juan

def func36(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    david = a
    return david

