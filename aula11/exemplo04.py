for i in range(3):
    print('\nMédia de Produção por funcionários')
    print(40*"=")

    try:
        total_produtos =float(input('Vendidos:' ))
        vendedores = int(input('Qtd de vendedores: '))

        media = total_produtos / vendedores
        print(f'Média: {media}')

    except Exception as e:
        print(f'Erro inesperado!!! {e}')