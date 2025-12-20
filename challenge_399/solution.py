vals = {chr(i + 96): i for i in range(1, 27)}
print(sum([vals[c] for c in list(input("input: "))]))
