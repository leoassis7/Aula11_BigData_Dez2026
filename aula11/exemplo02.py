# print('\nMédia de Produção por funcionários')
# print(30*"=")

# try:
#     total_produtos =float(input('Vendidos:' ))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')
# except valueError:
#     print('\nErro!! Informe apenas')
# *******************************************************

# print('\nMédia de Produção por funcionários')
# print(40*"=")

# try:
#     total_produtos =float(input('Vendidos:' ))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')
# except ValueError:
#     print('\nErro!! Informe apenas')

# except ZeroDivisionError:
#     print('\nErro!! quantidade de vendedores não pode ser Zero')

#***********************************************************************
# print('\nMédia de Produção por funcionários')
# print(40*"=")

# try:
#     total_produtos =float(input('Vendidos:' ))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')
# except (ValueError, ZeroDivisionError):
#     print('Erro: Não digite letras e nem Zero para Vendedores ')

#**************************************************************************

print('\nMédia de Produção por funcionários')
print(40*"=")

try:
    total_produtos =float(input('Vendidos:' ))
    vendedores = int(input('Qtd de vendedores: '))

    media = total_produtos / vendedores
    print(f'Média: {media}')
except (ValueError, ZeroDivisionError):
    print('Erro: Não digite letras e nem Zero para Vendedores ')

except KeyboardInterrupt:
    print('\nPrograma ecerrado pelo usuário')
