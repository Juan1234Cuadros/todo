def func43(s):
    david = s[::-1]
    return david

def func44(n):
    cuadros = 1
    i = 1
    while i<=n:
        cuadros *= i
        i += 1
    return cuadros

def func45(s):
    molina = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            molina += 1
    return molina

