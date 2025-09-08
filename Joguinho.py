import random
import time
import os

frutas = ["🍎 Maçã", "🍌 Banana", "🍉 Melancia", "🍍 Abacaxi", "🍓 Morango"]
bombas = ["💣 Bomba"]

pontos = 0

print("=== FRUTA NINJA DE TEXTO ===")
print("Corte as frutas digitando o nome delas!")
print("Cuidado com a BOMBA 💣\n")
time.sleep(2)

while True:
    os.system("cls" if os.name == "nt" else "clear")  # limpa tela
    item = random.choice(frutas + bombas)
    print(f"\nO que apareceu: {item}")

    inicio = time.time()
    resposta = input("Digite rápido o nome (ou deixe passar): ")
    fim = time.time()

    if fim - inicio > 2:  # limite de tempo
        print("⏱ Você foi lento demais! A fruta caiu...")
        continue

    if "Bomba" in item and resposta.lower() == "bomba":
        print("💥 Você cortou a BOMBA! -2 pontos")
        pontos -= 2
    elif any(fruta.split()[1].lower() in resposta.lower() for fruta in frutas) and item in frutas:
        print("✂️ Fruta cortada! +1 ponto")
        pontos += 1
    else:
        print("❌ Errou o corte!")

    print(f"Pontuação: {pontos}")

    if pontos >= 10:
        print("\n🎉 Você venceu o jogo!")
        break
