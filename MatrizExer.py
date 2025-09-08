tab = int(input("Digite o numero a qual tu deseja a tabuada:"))

print("-" * 10)
for c in range(10):
    c += 1
    math = tab * c
    print(f'{tab} X {c} = {math}')

print("-" * 10)