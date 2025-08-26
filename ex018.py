from math import radians, sin, cos, tan
ang = float(input('Digite o angulo desejado: '))
print('O angulo de {} tem o SENO de {:.2f}'.format(ang, sin(radians(ang))))
print('O angulo de {} tem o COSSENO de {:.2f}'.format(ang, cos(radians(ang))))
print('O angulo de {} tem o TANGENTE de {:.2f}'.format(ang, tan(radians(ang))))