def func94(n):
    molina = 1
    i = 1
    while i<=n:
        molina *= i
        i += 1
    return molina

def func95(s):
    juan_david = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            juan_david += 1
    return juan_david

def func96(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    david_cuadros = a
    return david_cuadros

