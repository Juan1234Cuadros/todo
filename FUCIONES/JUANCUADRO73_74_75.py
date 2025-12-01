def func73(s):
    molina = s[::-1]
    return molina

def func74(n):
    juan_david = 1
    i = 1
    while i<=n:
        juan_david *= i
        i += 1
    return juan_david

def func75(s):
    david_cuadros = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            david_cuadros += 1
    return david_cuadros

