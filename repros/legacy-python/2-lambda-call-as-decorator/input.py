def twice(f):
    return lambda: f() * 2

def main(n):
    @twice
    def g():
        return n
    return g()

print(main(21))
