saldo = 1000  

while True:

    try:
        dinheiro = float(input('Digite o valor desejado: '))
        operacao = saldo - dinheiro

        if dinheiro < 10:
            print('Saque mínimo R$ 10,00')

        elif operacao < 0:
            print('\nSaque maior que o saldo, operação indispnível')

        else:
            saldo = operacao
            print(f'\nSaldo do restande: R$ {operacao}')
            print(f'\nValor sacado: R$ {dinheiro}')

    except ValueError:
        print('Digite apenas números')

    except KeyboardInterrupt:
        print(f'Operação cancelada pelo usuário')

    pergunta = input('Deseja continuar[S/N]: ?').upper()

    
    if pergunta == 'N':
        print('Operação Finazada')
        break

     
            
  

    


