import numpy as np

grad = 5
p = np.random.randint(-10, 11, size=grad + 1)
q = np.random.randint(-10, 11, size=grad + 1)

r_dir = np.convolve(p, q)

lung = len(p) + len(q) - 1
spectru_p = np.fft.fft(p, lung)
spectru_q = np.fft.fft(q, lung)
prod_spec = spectru_p * spectru_q

r_fft_cplx = np.fft.ifft(prod_spec)
r_fft = np.round(r_fft_cplx.real).astype(int)

dif = np.max(np.abs(r_dir - r_fft))

print("Coeficienti p:", p)
print("Coeficienti q:", q)
print("Produs direct:", r_dir)
print("Produs FFT:   ", r_fft)
print("Eroare maxima:", dif)