def main():
    return helper()

def other(x: main()) -> None:
    pass

def helper():
    return 1

print(main(), other.__annotations__)
