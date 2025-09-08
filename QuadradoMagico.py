def is_quadrado_magico(matriz):
    n = len(matriz)
    soma_magica = sum(matriz[0])

    # Verifica linhas
    for linha in matriz:
        if sum(linha) != soma_magica:
            return False

    # Verifica colunas
    for j in range(n):
        soma_coluna = sum(matriz[i][j] for i in range(n))
        if soma_coluna != soma_magica:
            return False

    # Verifica diagonais
    diag_principal = sum(matriz[i][i] for i in range(n))
    diag_secundaria = sum(matriz[i][n - 1 - i] for i in range(n))

    return diag_principal == soma_magica and diag_secundaria == soma_magica


print(is_quadrado_magico([[2, 7, 6], [9, 5, 1], [4, 3, 8]]))  # True