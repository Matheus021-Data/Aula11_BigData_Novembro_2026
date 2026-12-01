# print('\nMédia de produção por funcionários')
# print(40*'=')

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de Vendedores: '))

#     media = total_produtos/vendedores
#     print(f'Media: {media}')

# except ValueError:
#     print('\nERRO! Informe apenas múmeros...')

#------------------------------------------------------------

# print('\nMédia de produção por funcionários')
# print(40*'=')

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de Vendedores: '))

#     #if vendedores != 0: fazer uma condicional
#     media = total_produtos/vendedores
#     print(f'Media: {media}')

# except ValueError: #tratar erro de string em númerores
#     print('\nERRO! Informe apenas múmeros...')

# except ZeroDivisionError: #tratar erro do zero
#     print('\nErro! Vendedor não pode ser zero')

#====================================================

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

