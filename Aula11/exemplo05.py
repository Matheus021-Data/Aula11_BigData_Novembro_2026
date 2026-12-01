print('\nMédia de produção por funcionários')
print(40*'=')

try: 
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Qtd de Vendedores: '))
    media = total_produtos/vendedores
    
except Exception as e: #Exception pegou os erros generalizados e esse 'as' atribui APELIDOS, e o igual '==' é para verdadeiro ou falso 
    print(f'Erro inesperado!!!!! {e}')

else: #caso a media não tenha nenhum erro vem mostra a media que no else
    print(40*'=')
    print(f'Media: {media}')

finally:
    print(f'Operação realizada finalizada!')

print('\nPrograma encerrado')