print('\nMédia de Produção por funcionários')
print(40*"=")

try:
    total_produtos =float(input('Vendidos:' ))
    vendedores = int(input('Qtd de vendedores: '))
    media = total_produtos / vendedores
   
except Exception as e:
    print(f'Erro inesperado!!! {e}')

else:
    print(f'Média: {media}')

finally:
    print(f'Operação realizada com sucesso!')

print('\nPrograma encerrado!!!')