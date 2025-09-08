
filmes = [
    {"titulo": "Matrix", "ano": 1999, "genero": ["Ficção Científica", "Ação"], "rating": 8.7},
    {"titulo": "O Poderoso Chefão", "ano": 1972, "genero": ["Crime", "Drama"], "rating": 9.2},
    {"titulo": "Interestelar", "ano": 2014, "genero": ["Ficção Científica", "Aventura"], "rating": 8.6},
    {"titulo": "Parasita", "ano": 2019, "genero": ["Drama", "Suspense"], "rating": 8.6},
    {"titulo": "Toy Story", "ano": 1995, "genero": ["Animação", "Comédia"], "rating": 8.3}
]


# Tarefas
def listar_filmes_por_ano(ano):
    resultado = []
    for x in filmes:
        if x["ano"] >= ano:
            resultado.append(x)
    return resultado


def media_ratings():
    b = 0
    for x in filmes:
        b += x["rating"]
        total = b / len(filmes)
    return round(total, 1)


def recomendar(genero):
    filmes_genero = []
    for filme in filmes:
        if genero in filme["genero"]:
            filmes_genero.append(filme)

    # Ordenar por rating em ordem decrescente
    filmes_genero.sort(key=lambda x: x["rating"], reverse=True)
    return filmes_genero


def buscar_por_titulo(termo):
    resultado = []
    termo_lower = termo.lower()
    for filme in filmes:
        if termo_lower in filme["titulo"].lower():
            resultado.append(filme)
    return resultado


# Bônus (opcional)
def adicionar_filme(titulo, ano, genero, rating):

    # Validações
    if ano < 1880 or ano > 2025:
        raise ValueError("Ano deve estar entre 1880 e 2025")

    if rating < 0 or rating > 10:
        raise ValueError("Rating deve estar entre 0 e 10")

    if not isinstance(genero, list) or not all(isinstance(g, str) for g in genero):
        raise ValueError("Gênero deve ser uma lista de strings")

    # Adicionar o novo filme
    novo_filme = {
        "titulo": titulo,
        "ano": ano,
        "genero": genero,
        "rating": rating
    }
    filmes.append(novo_filme)


# Testes (execute para verificar)
if __name__ == "__main__":
    print("=== Desafio Python: Análise de Filmes ===")

    # Teste 1
    print("\n1. Filmes após 2000:")
    print(listar_filmes_por_ano(2000))  # Deve mostrar Interestelar e Parasita

    # Teste 2
    print("\n2. Média de ratings:")
    print(media_ratings())  # Deve retornar 8.7

    # Teste 3
    print("\n3. Recomendações de Ficção Científica:")
    print(recomendar("Ficção Científica"))  # Matrix (8.7) e Interestelar (8.6)

    # Teste 4
    print("\n4. Busca por 'Toy':")
    print(buscar_por_titulo("Toy"))  # Toy Story

    # Teste Bônus
    try:
        print("\n5. Adicionando novo filme:")
        adicionar_filme("Inception", 2010, ["Ficção Científica", "Ação"], 8.8)
        print("Filme adicionado com sucesso!")
        print("Lista atualizada de filmes:")
        for filme in filmes:
            print(f"- {filme['titulo']} ({filme['ano']})")
    except ValueError as e:
        print(f"Erro: {e}")