#Executar por 3x
for i in range(3):
    print('\nMédia de produção por funcionários')
    print(40*'=')

    try: 
        total_produtos = float(input('Vendidos: '))
        vendedores = int(input('Qtd de Vendedores: '))

        media = total_produtos/vendedores
        print(f'Media: {media}')

    except Exception as e: #Exception pegou os erros generalizados e esse 'as' atribui APELIDOS, e o igual '==' é para verdadeiro ou falso 
        print(f'Erro inesperado!!!!! {e}')