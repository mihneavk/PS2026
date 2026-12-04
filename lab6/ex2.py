import numpy as np
import matplotlib.pyplot as plt

dim = 100
x_init = np.random.rand(dim)

x_it1 = np.convolve(x_init, x_init)
x_it2 = np.convolve(x_it1, x_it1)
x_it3 = np.convolve(x_it2, x_it2)

lista_al = [x_init, x_it1, x_it2, x_it3]
titluri = ["Semnal initial", "Iteratia 1", "Iteratia 2", "Iteratia 3"]

fig, axe = plt.subplots(4, 1, figsize=(10, 8))
for i in range(4):
    axe[i].plot(lista_al[i])
    axe[i].set_title(titluri[i])
    axe[i].grid(True)

plt.tight_layout()
plt.savefig("ex2a.pdf")
plt.show()

bloc = np.zeros(dim)
bloc[40:60] = 1.0

b_it1 = np.convolve(bloc, bloc)
b_it2 = np.convolve(b_it1, b_it1)
b_it3 = np.convolve(b_it2, b_it2)

lista_bl = [bloc, b_it1, b_it2, b_it3]

fig2, axe2 = plt.subplots(4, 1, figsize=(10, 8))
for i in range(4):
    axe2[i].plot(lista_bl[i], color='orange')
    axe2[i].set_title(titluri[i] + " - Bloc")
    axe2[i].grid(True)

plt.tight_layout()
plt.savefig("ex2b.pdf")
plt.show()