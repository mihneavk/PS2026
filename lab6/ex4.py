import numpy as np
import matplotlib.pyplot as plt

dim = 20
depl = 6
v = np.arange(dim)
x = np.random.rand(dim)
y = np.roll(x, depl)

fft_x = np.fft.fft(x)
fft_y = np.fft.fft(y)

prod_fft = fft_x * fft_y
imp_fft = fft_y / fft_x

rez_prod = np.fft.ifft(prod_fft).real
rez_imp = np.fft.ifft(imp_fft).real

depl_rec = np.argmax(rez_imp)
print("Deplasare reala:", depl)
print("Deplasare recuperata prin impartire:", depl_rec)

fig, axe = plt.subplots(3, 1, figsize=(10, 7))
axe[0].stem(v, x)
axe[0].stem(v, y, linefmt='r--', markerfmt='ro')
axe[0].set_title("Vector aleator x si deplasat y")

axe[1].stem(v, rez_prod)
axe[1].set_title("IFFT(FFT(x) * FFT(y))")

axe[2].stem(v, rez_imp)
axe[2].set_title("IFFT(FFT(y) / FFT(x))")

plt.tight_layout()
plt.savefig("ex4.pdf")
plt.show()