nome = str(input('Digite seu nome completo: '))
split = nome.split()
print('muito prazer em te conhecer {} {}'.format(split[0],split[-1])) #coloque -1 para escolher o ultimo objeto da lista