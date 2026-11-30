def with_sentinel(items):
    return *items, None

def main():
    out = []
    for x in with_sentinel([1, 2]):
        out.append(x)
    return out

print(main())
