import random

print("🌍 PROVA DE GEOGRAFIA ")
print("Derrote o PROF DE GEOGRAFIA e domine o conhecimento!\n")

vida = 5
xp = 0

def batalha(pergunta, opcão, resposta,):
    global vida, xp

    print("\n⚔️ DESAFIO:")
    print(pergunta)
    print(opcão)

    r = input("Resposta (A/B/C/D): ").upper()

    if r == resposta:
        ganho = random.randint(1, 3)
        xp += ganho
        print(f"✔️ Acertou! +{ganho} XP")
    else:
        vida -= 1
        print("❌ Errou! -1 vida")


# 🌱 FASE NORMAL
batalha("Terremotos acontecem por:", ["A) Clima", "B) Placas tectônicas", "C) Ventos", "D) Chuvas"], "B")
batalha("Clima é:", ["A) Agora", "B) Momento Atual", "C) Padrão atmosférico", "D) Hora"], "C")
batalha("Divergente é:", ["A) Colidir", "B) Separar", "C) Parar", "D) Destruir"], "B")
batalha("Brasil fica na:", ["A) Europa", "B) África", "C) América do Sul", "D) Ásia"], "C")
batalha("Movimento convergente causa:", ["A) Separação", "B) Montanhas e vulcões", "C) Chuvas", "D) Rios"], "B")
batalha("Movimento transformante causa:", ["A) Terremotos", "B) Neve", "C) Florestas", "D) Oceanos"], "A")
batalha("Escala de um mapa serve para:", ["A) Clima", "B) Distância", "C) Vegetação", "D) Temperatura"], "B")
batalha("Legenda de mapa serve para:", ["A) Medir rios", "B) Explicar símbolos", "C) Criar países", "D) Mostrar clima"], "B")
batalha("A Linha do Equador divide:", ["A) Leste/Oeste", "B) Norte/Sul", "C) Países", "D) Oceanos"], "B")
batalha("Latitude mede:", ["A) Norte e Sul", "B) Leste e Oeste", "C) Altura", "D) Temperatura"], "A")
batalha("Longitude mede:", ["A) Norte e Sul", "B) Leste e Oeste", "C) Clima", "D) Vegetação"], "B")
batalha("O Brasil está localizado:", ["A) Europa", "B) África", "C) América do Sul", "D) Ásia"], "C")
batalha("Tsunamis geralmente são causados por:", ["A) Ventos", "B) Terremotos submarinos", "C) Chuvas", "D) Vulcões terrestres"], "B")
batalha("Clima tropical possui:", ["A) Muito frio", "B) Altas temperaturas", "C) Neve constante", "D) Clima seco extremo"], "B")
batalha("O núcleo terrestre ajuda no:", ["A) Movimento das placas", "B) Crescimento das plantas", "C) Formação da chuva", "D) Movimento dos rios"], "A")
batalha("Mapa político mostra:", ["A) Relevo", "B) Vegetação", "C) Fronteiras", "D) Clima"], "C")
batalha("Mapa físico mostra:", ["A) Países", "B) Relevo", "C) Economia", "D) Capitais"], "B")
batalha("Vulcões acontecem quando:", ["A) Magma sobe", "B) Chove muito", "C) Venta forte", "D) O solo congela"], "A")
batalha("Tempo é:", ["A) Longo prazo", "B) Condição momentânea", "C) Tipo de clima", "D) Relevo"], "B")
batalha("Erosão é:", ["A) Formação de montanhas", "B) Desgaste do solo", "C) Formação de rios", "D) Movimento do magma"], "B")
batalha("O Círculo de Fogo do Pacífico possui:", ["A) Poucos terremotos", "B) Muitos vulcões e terremotos", "C) Apenas desertos", "D) Apenas florestas"], "B")
batalha("Movimento divergente faz as placas:", ["A) Colidirem", "B) Se afastarem", "C) Pararem", "D) Congelarem"], "B")
batalha("A altitude influencia principalmente:", ["A) Temperatura", "B) Oceanos", "C) Fusos horários", "D) Longitude"], "A")
batalha("Fusos horários existem por causa:", ["A) Do relevo", "B) Da rotação da Terra", "C) Das chuvas", "D) Das placas tectônicas"], "B")

# 💀 BOSS FINAL
print("\n💀 BOSS FINAL: PROF DE GEOGRAFIA")
boss = 12

while boss > 0 and vida > 0:

    print("\n👨‍🏫 Professor pergunta:")
    r = input("O que causa terremotos? (A/B/C/D): ").upper()

    if r == "B":
        boss -= 4
        print("🔥 Acertou! dano no professor")
    else:
        vida -= 1
        print("💀 Errou! explicação pesada")

    if boss <= 0:
        break

    r = input("Clima é: (A) Agora (B) Longo prazo (C) Chuva (D) Hora: ").upper()

    if r == "B":
        boss -= 2
        print("🔥 Acertou!")
    else:
        vida -= 1
        print("💀 Errou!")


# 🏁 FINAL
print("\n🏁 RESULTADO FINAL")
print(f"❤️ Vida: {vida}")
print(f"⭐ XP: {xp}")

if boss <= 0:
    print("🏆 VOCÊ DERROTOU O PROF DE GEOGRAFIA E TIROU DEZ!⭐")
else:
    print("📚 VOCÊ PRECISA ESTUDAR MAIS!")