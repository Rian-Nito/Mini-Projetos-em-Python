def para_romano(numero):
    if not 1 <= numero <= 3999:
        raise ValueError("O número deve estar entre 1 e 3999")

    valores = [
        (1000, 'M'),
        (900, 'CM'),
        (500, 'D'),
        (400, 'CD'),
        (100, 'C'),
        (90, 'XC'),
        (50, 'L'),
        (40, 'XL'),
        (10, 'X'),
        (9, 'IX'),
        (5, 'V'),
        (4, 'IV'),
        (1, 'I')
    ]

    romano = []
    for valor, simbolo in valores:
        while numero >= valor:
            romano.append(simbolo)
            numero -= valor
    return ''.join(romano)


# Teste o conversor
if __name__ == "__main__":
    while True:
        try:
            entrada = input("Digite um número (1-3999) ou 'sair': ")
            if entrada.lower() == 'sair':
                break
            numero = int(entrada)
            print(f"{numero} em romanos: {para_romano(numero)}")
        except ValueError as e:
            print(f"Erro: {e}")