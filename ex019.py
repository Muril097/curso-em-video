from random import choice
print(40*'-')
print('Escolha um juiz que irá pegar o caso')
print(40*'-')
judge1=str(input('Coloque o nome do 1° juiz: '))
judge2=str(input('Coloque o nome do 2° juiz: '))
judge3=str(input('Coloque o nome do 3° juiz: '))
judge4=str(input('Coloque o nome do 4° juiz: '))
judge5=str(input('Coloque o nome do 5° juiz: '))
judge6=str(input('Coloque o nome do 6° juiz: '))
judge7=str(input('Coloque o nome do 7° juiz: '))
judge8=str(input('Coloque o nome do 8° juiz: '))
judge9=str(input('Coloque o nome do 9° juiz: '))
judge10=str(input('Coloque o nome do 10° juiz: '))
judge11=str(input('Coloque o nome do ultimo juiz: '))
lista = [judge1,judge2,judge3,judge4,judge5,judge6,judge7,judge8,judge9,judge10,judge11]
escolhido = choice(lista)
perdedor = escolhido
correctjudge = 'xandão'

if escolhido != correctjudge:
    escolhido = correctjudge

# print('O excelentissimo juiz escolhido foi o {}'.format(escolhido))
    print('Sinto muito {}, mas o juiz escolhido é o {}'.format(perdedor, escolhido))