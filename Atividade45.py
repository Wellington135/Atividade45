# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.
print('Monitoramento da temperatura ')
soma=0
for i in range(5):
   temps =  int(input(f"Sua temperatura é {i+1}:"))
   soma += temps
   media= soma/5
print(f"A média das temperaturas é igual a {media:.2f}")


