for i in range(3):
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


