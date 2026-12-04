import numpy as np
import matplotlib.pyplot as plt

def fer_drept(nw):
    w = np.ones(nw)
    return w

def fer_hanning(nw):
    n = np.arange(nw)
    unghi = (2.0 * np.pi * n) / nw
    w = 0.5 * (1.0 - np.cos(unghi))
    return w

frec = 100.0
amp = 1.0
faza = 0.0
nw = 200
fe = 2000.0

n = np.arange(nw)
t = n / fe
semnal = amp * np.sin(2.0 * np.pi * frec * t + faza)

w_dr = fer_drept(nw) # nu face nimic doar ca sa vad
w_han = fer_hanning(nw)

sem_dr = semnal * w_dr
sem_han = semnal * w_han

fig, axe = plt.subplots(2, 1, figsize=(10, 6))
axe[0].plot(t, sem_dr)
axe[0].set_title("Sinusoida cu fereastra dreptunghiulara")
axe[0].set_ylabel("Amplitudine")
axe[0].grid(True)

axe[1].plot(t, sem_han, color='green')
axe[1].set_title("Sinusoida cu fereastra Hanning")
axe[1].set_xlabel("Timp [s]")
axe[1].set_ylabel("Amplitudine")
axe[1].grid(True)

plt.tight_layout()
plt.savefig("ex5.pdf")
plt.show()