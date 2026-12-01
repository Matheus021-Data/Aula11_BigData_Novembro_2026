#Executar por 3x

for i in range(3):
    print('\nMédia de produção por funcionários')
    print(40*'=')

    try: 
        total_produtos = float(input('Vendidos: '))
        vendedores = int(input('Qtd de Vendedores: '))

        media = total_produtos/vendedores
        print(f'Media: {media}')

    except (ValueError, ZeroDivisionError): #aqui simplificamos
        print(f'\nErro: Não digite letras, e zero para vendedores')

    except KeyboardInterrupt: #usuário quando usa o ctrl + c ou quando parar mesmo forçadamente
        print(f'\nPrograma interrompido pelo usuário')