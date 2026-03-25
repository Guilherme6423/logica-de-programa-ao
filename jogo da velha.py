tabuleiro = [
[' ', ' ', ' '],
[' ', ' ', ' '],
[' ', ' ', ' '],
]

jogador= 'x'

def exibeTabuleiro():
    for linha in tabuleiro:
        print('|'.join (linha))
        print('─' * 5)
        
def jogada (linha, coluna):
    if ( not 0 <= linha <= 2 or 
     not 0 <= coluna <= 2 or 
     tabuleiro [linha] [coluna] != ' '
     ) :
     print('Jogada invalida ')
     return jogador
    tabuleiro [linha] [coluna] = jogador
    return 'O' if jogador == 'x' else 'x'

def temGanhador():
    for linha in range (3):
        if (
          tabuleiro[linha] [0] != ' 'and  
         tabuleiro [linha] [0] == tabuleiro [linha][1] and
         tabuleiro [linha] [0] == tabuleiro [linha][2]
        ):
         print(f'{tabuleiro[linha][0]} GANHOU!!!')
         return True
      
        for linha in range (3):
         if (
          tabuleiro [0][coluna] != ' 'and  
          tabuleiro [0][coluna] == tabuleiro [1][coluna] and
          tabuleiro [0][coluna] == tabuleiro [2][coluna]
        ):
            print(f'{tabuleiro[0][coluna]} GANHOU!!!')
            return True      
     #diagonal
    if(
       tabuleiro [1][1] != ' 'and
        ( 
            ( 
             
             tabuleiro [0][0] == tabuleiro [1][1]and 
             tabuleiro [0][0] == tabuleiro [2][2]
            ) or
            (
             tabuleiro [0][2] == tabuleiro [1][1]and 
             tabuleiro [1][1] == tabuleiro [2][0]

            )

        )
      ):
            print(f'{tabuleiro[1][1]} GANHOU!!!')
            return True
    return False 

def temEmpate():
   for linha in range(3):
      for coluna in range (3):
       if tabuleiro [linha] [coluna] == ' ' :
          return False
   print('EMPATE!!!')
   return True

while True:
    print (f'Jogador da vez {jogador}')
    try:    
      linha = int(input('Digite a linha: '))
      coluna = int (input('Digite a coluna: '))
      jogador =  jogada (linha, coluna )
    except (IndexError , ValueError):
      print('------------------------------')
      print('Digite um valor entre 0 e 2')
     
    exibeTabuleiro()
    if temGanhador() or temEmpate():
     break 
