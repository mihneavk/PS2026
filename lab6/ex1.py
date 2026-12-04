import numpy as np
import matplotlib.pyplot as plt

b_val = 1
t = np.linspace(-3, 3, 1000)
x_orig = np.sinc(b_val * t) ** 2

lista_fe = [1.0, 1.5, 2.0, 4.0]

fig, axe = plt.subplots(2, 2, figsize=(12, 8))
axe = axe.flatten()

for i, fe in enumerate(lista_fe):
    ts = 1.0 / fe
    n_min = int(np.ceil(-3.0 / ts))
    n_max = int(np.floor(3.0 / ts))
    n = np.arange(n_min, n_max + 1)

    t_es = n * ts
    x_es = np.sinc(b_val * t_es) ** 2

    x_rec = np.zeros_like(t)
    for k in range(len(n)):
        arg = (t - t_es[k]) / ts
        puls = x_es[k] * np.sinc(arg)
        x_rec = x_rec + puls

    ax = axe[i]
    ax.plot(t, x_orig, 'k-', linewidth=1.5)
    ax.stem(t_es, x_es, linefmt='C1-', markerfmt='C1o', basefmt=' ')
    ax.plot(t, x_rec, 'g--', linewidth=1.5)
    ax.set_title(f"Fs = {fe:.2f} Hz")
    ax.set_xlabel("t [s]")
    ax.set_ylabel("Amplitudine")
    ax.set_xlim(-3, 3)
    ax.set_ylim(-0.2, 1.2)
    ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig("ex1.pdf")
plt.show()