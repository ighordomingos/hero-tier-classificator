hero = {
    "name": "Dorian",
    "gender": "Male",
    "class": "Warrior",
    "age": "27",
}

xp_hero = 1

jornada_ativa = True
print (f"A jornada de {hero['name']} começou!")

# <<< Game loop >>>
while jornada_ativa:
    print("O que o herói vai fazer agora?")
    print("1) Treinar combate")
    print("2) Meditar e focar a mente")
    print("3) Explorar caverna")
    print("4) Trabalho braçal no campo")
    print("5) Encerrar jornada")

    choice = input("Você deve escolher (1-5)")

    match choice:
        case "1":
            print(f"\n {hero['name']} empunhou a espada e treinou com bonecos de treino! (+100 xp)")
            xp_hero += 100
        case "2":
            print(f"\n🧘 {hero['name']} sentou-se em silêncio e meditou sob a árvore da vida. (+ 75 xp)")
            xp_hero += 75
        case "3":
            print(f"{hero['name']} acendeu a tocha e se aventurou na caverna. (+ 300 xp)")
            xp_hero += 300
        case "4":
            print(f"{hero['name']} Arregaçou as mangas e foi trabalhar. (+225 xp)")
            xp_hero += 225
        case "5":
            print(f"A jornada chegou ao fim. {hero['name']} obteve {xp_hero} de experiência.")
            jornada_ativa = False
            continue
        case _:
            print("Ação inválida. Escolha um número de 1-5.")
            continue

# Rank sistem classificator
if xp_hero <= 999:
    rank = "Iron"
elif xp_hero <= 1999:
    rank = "Bronze"
elif xp_hero <= 4999:
    rank = "Silver"
elif xp_hero <= 6999:
    rank = "Gold"
elif xp_hero <= 7999:
    rank = "Platinum"
elif xp_hero <= 8999:
    rank = "Ascendant"
elif xp_hero <= 9999:
    rank = "Imortal"
else:
    rank = "Rashare"

print(f"{hero['name']} está no rank {rank}")