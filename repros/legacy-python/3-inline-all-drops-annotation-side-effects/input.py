seen = []

def note(t):
    seen.append(t)
    return t

def double(x: note(int)) -> note(int):
    return x * 2

def main():
    return double(21)

print(main(), seen)
