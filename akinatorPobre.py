perguntas = [['o seu animal gosta de bananas ', 'macaco (Gabriel)']]

while True:
 print('pense em um animal')

 acertou = False
 for pergunta in perguntas:
     resposta = input (f'{pergunta[0]} (s/n) : ')
     if resposta.lower() == 's':
      print(f'voce pesou em {pergunta [1]}!')
      acertou = True 
     break
    
 acertou = False
 animal = input ('desisto, em qual animal voce pensou ?')
 novapergunta = input ('qual pergunta voce faria para diferenciar ?')
 perguntas.append([novapergunta, animal])
 resposta = input('quer jogar novamente ? (s/n): ')
 if resposta.lower () != 's':