# Gerador de Fichas Padrão para RPG
# Simples, no terminal. Permite criar uma ficha básica com atributos clássicos.

import random

def rolar_atributo():
    # Rola 4d6 e soma os 3 maiores (método clássico de D&D)
    dados = [random.randint(1, 6) for _ in range(4)]
    return sum(sorted(dados)[1:])

def gerar_ficha(nome):
    ficha = {
        "Nome": nome,
        "Força": rolar_atributo(),
        "Destreza": rolar_atributo(),
        "Constituição": rolar_atributo(),
        "Inteligência": rolar_atributo(),
        "Sabedoria": rolar_atributo(),
        "Carisma": rolar_atributo(),
        "Vida Inicial": random.randint(5, 12),
        "Classe": random.choice(["Guerreiro", "Mago", "Clérigo", "Ladino", "Arqueiro"]),
        "Raça": random.choice(["Humano", "Elfo", "Anão", "Orc", "Tiefling"])
    }
    return ficha

print("=== GERADOR DE FICHA DE RPG ===")
nome = input("Nome do personagem: ")
ficha = gerar_ficha(nome)

print("\n===== FICHA GERADA =====")
for k, v in ficha.items():
    print(f"{k}: {v}")

