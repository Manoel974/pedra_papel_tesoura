import random

def jogar() :
    
    opcoes = ["pedra", "papel", "tesoura"]

    jogador = input("Escolha pedra, papel ou tesoura: ").lower()

    if jogador not in opcoes:
        print("Opção inválida")
        return
    
    computador = random.choices(opcoes)

    print(f'Você escolheu: {jogador}')
    print(f'Computador escolheu: {computador}')

    if jogador == computador:
        print('Empate')
    elif (
        (jogador == 'pedra' and computador == "tesoura") or
        (jogador == "tesoura" and computador == 'papel') or
        (jogador == 'papel' and computador == 'pedra')
    ):
        print('Você ganhou :)')
    else:
        print('Você perdeu ;-;')
    
while True:
    jogar()
    novamente = input('\nQuer jogar novamente? (s/n) : ').lower()
    if novamente != "s":
        print('Obrigador por jogar')
        break    

