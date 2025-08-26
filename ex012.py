preco = float(input('Qual é o preço do produto ? R$: '))
print('O produto que custava R${}, com o desconto de 5% vai custar R${:.2f}'.format(preco, preco - (preco * 0.05)))