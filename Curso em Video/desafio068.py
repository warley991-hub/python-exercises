import random

def validar_resposta(respostas_validas):
    while True:
        escolha_usuario = input('Escolhe PAR ou ÍMPAR? ').strip().lower()
        if escolha_usuario in respostas_validas:
            return escolha_usuario
        print(f'Escolha uma opção válida! ({", ".join(respostas_validas)})')

def ler_valor_usuario():
    while True:
        try:
            return int(input('Digite um número: '))
        except ValueError:
            print('Digite um número inteiro!')

def valor_pc():
    return random.randint(0, 10)

def quem_venceu(par_ou_impar_usuario, numero_usuario, numero_computador):
    soma = numero_usuario + numero_computador
    resultado = 'par' if soma % 2 == 0 else 'ímpar'
    
    print(f'Você escolheu {numero_usuario} e o computador escolheu {numero_computador}.')
    print(f'A soma dá {soma}, que é {resultado.upper()}!')

    usuario_escolheu_par = par_ou_impar_usuario in ('par', 'p')
    soma_eh_par = (resultado == 'par')

    if usuario_escolheu_par == soma_eh_par:
        print('Você venceu!')
        return True
    
    print('Você perdeu!')
    return False

def main():
    contador_vitorias = 0
    respostas_validas = ['par', 'ímpar', 'impar', 'p', 'i']

    while True:
        par_ou_impar_usuario = validar_resposta(respostas_validas)
        numero_usuario = ler_valor_usuario()
        numero_computador = valor_pc()

        if quem_venceu(par_ou_impar_usuario, numero_usuario, numero_computador):
            contador_vitorias += 1
        else:
            print(f'GAME OVER! Você venceu {contador_vitorias} vez(es) consecutiva(s)!')
            break

if __name__ == '__main__':
    main()
