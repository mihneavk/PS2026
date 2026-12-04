import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

date = np.genfromtxt("Train.csv", delimiter=",", skip_header=1, usecols=2)
nr_ore = 3 * 24
x = date[:nr_ore]
ore = np.arange(nr_ore)

ferestre = [5, 9, 13, 17]
plt.figure(figsize=(12, 5))
plt.plot(ore, x, label="Semnal brut", linewidth=2)
for w in ferestre:
    nucleu = np.ones(w) / w
    x_med = np.convolve(x, nucleu, mode="valid")
    plt.plot(x_med, label=f"w = {w}")
plt.title("Filtru medie alunecatoare")
plt.xlabel("Timp [ore]")
plt.ylabel("Vehicule")
plt.legend()
plt.grid(True)
plt.savefig("ex6b.pdf")
plt.show()

fe = 1.0 / 3600.0
f_nyq = fe / 2.0
f_taiere = 1.0 / (8.0 * 3600.0)
wn = f_taiere / f_nyq

ordin = 5
rp_init = 5
b_but, a_but = signal.butter(ordin, wn, btype="low")
b_che, a_che = signal.cheby1(ordin, rp_init, wn, btype="low")

y_but = signal.filtfilt(b_but, a_but, x)
y_che = signal.filtfilt(b_che, a_che, x)

plt.figure(figsize=(12, 5))
plt.plot(ore, x, label="Semnal brut", alpha=0.6)
plt.plot(ore, y_but, label="Butterworth (N=5)", linewidth=2)
plt.plot(ore, y_che, label="Chebyshev (N=5, rp=5)", linewidth=2)
plt.title("Comparatie Butterworth vs Chebyshev")
plt.xlabel("Timp [ore]")
plt.ylabel("Vehicule")
plt.legend()
plt.grid(True)
plt.savefig("ex6de.pdf")
plt.show()

fig, axe = plt.subplots(2, 1, figsize=(12, 8))
for ord_test in [2, 5, 9]:
    bb, ab = signal.butter(ord_test, wn, btype="low")
    yb = signal.filtfilt(bb, ab, x)
    axe[0].plot(ore, yb, label=f"Butterworth ordin {ord_test}")
axe[0].plot(ore, x, "k--", alpha=0.4, label="Brut")
axe[0].set_title("Efectul ordinului la Butterworth")
axe[0].legend()
axe[0].grid(True)

for rp_test in [0.5, 5, 12]:
    bc, ac = signal.cheby1(5, rp_test, wn, btype="low")
    yc = signal.filtfilt(bc, ac, x)
    axe[1].plot(ore, yc, label=f"Chebyshev rp = {rp_test} dB")
axe[1].plot(ore, x, "k--", alpha=0.4, label="Brut")
axe[1].set_title("Efectul parametrului rp la Chebyshev")
axe[1].legend()
axe[1].grid(True)

plt.tight_layout()
plt.savefig("ex6f.pdf")
plt.show()