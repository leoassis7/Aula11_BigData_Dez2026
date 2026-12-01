saldo = 1000
valor_minimo = 10

try:
    saque = float(input('Informe o valor a sacar R$: '))
    saldo_atual = saldo - saque
        
    if saque > saldo:
        print(f'Saldo Insuficiente, seu saldo é de R$ {saldo}')

    elif saque >= valor_minimo:
                print('Saque realizado com Sucesso!!!')
                print(f'Seu saldo atual é de R$ {saldo_atual}!')
    
    else:
        print(f'Valor mínimo para saque é de R$ {valor_minimo}')

except ValueError:
    print('Erro: Valor mínimo de saque é de R$ 10,00 ')



finally:
    
    print(f'Operação realizada com sucesso!')

print('\nPrograma encerrado!!!')
