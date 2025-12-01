def func64(n):
    david = 1
    i = 1
    while i<=n:
        david *= i
        i += 1
    return david

def func65(s):
    cuadros = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            cuadros += 1
    return cuadros

def func66(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    molina = a
    return molina

