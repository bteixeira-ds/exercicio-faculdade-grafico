import matplotlib.pyplot as plt

idades = [25, 39, 46, 19, 31, 55, 22, 28, 35, 42]

valores = [150, 89.90, 3500, 210, 250, 2700, 370, 280, 59.90, 520]

plt.bar(idades, valores)

plt.title("Relação entre Idade e Valor das Compras")

plt.xlabel("idade")
plt.ylabel("Valor da compra (R$)")

plt.show()