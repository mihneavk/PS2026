from scipy import datasets
import numpy as np
import matplotlib.pyplot as plt

img = datasets.face(gray=True).astype(float)
spec = np.fft.fft2(img)

def calc_snr(orig, proc):
    p_semn = np.sum(orig ** 2)
    p_er = np.sum((orig - proc) ** 2)
    return 10 * np.log10(p_semn / p_er)

fx = np.fft.fftfreq(img.shape[1])
fy = np.fft.fftfreq(img.shape[0])
gx, gy = np.meshgrid(fx, fy)
f_rad = np.sqrt(gx**2 + gy**2)

prag_snr = 25.0
f_taiere = 0.5
img_comp = img.copy()
snr_fin = 0.0
proc_pastr = 100.0

for f_crt in np.linspace(0.5, 0.01, 200):
    masca = f_rad <= f_crt
    spec_temp = spec * masca
    img_temp = np.fft.ifft2(spec_temp).real
    snr_crt = calc_snr(img, img_temp)
    if snr_crt >= prag_snr:
        f_taiere = f_crt
        img_comp = img_temp
        snr_fin = snr_crt
        proc_pastr = 100 * np.mean(masca)
    else:
        break

print(f'Frecventa taiere: {f_taiere:.4f}')
print(f'SNR obtinut: {snr_fin:.2f} dB')
print(f'Coeficienti pastrati: {proc_pastr:.2f}%')

fig, ax = plt.subplots(1, 2, figsize=(12, 5))
ax[0].imshow(img, cmap='gray')
ax[0].set_title('Original')
ax[1].imshow(img_comp, cmap='gray')
ax[1].set_title(f'Comprimat (SNR: {snr_fin:.2f} dB)')
plt.savefig("ex2.pdf")
plt.show()

### 3

np.random.seed(42)
zg_max = 200
zg = np.random.randint(-zg_max, high=zg_max + 1, size=img.shape)
img_zg = img + zg

snr_in = calc_snr(img, img_zg)

spec_zg = np.fft.fft2(img_zg)
f_filt = 0.08
spec_filt = spec_zg * (f_rad <= f_filt)
img_filt = np.fft.ifft2(spec_filt).real

snr_dup = calc_snr(img, img_filt)

print(f'SNR inainte: {snr_in:.2f} dB')
print(f'SNR dupa: {snr_dup:.2f} dB')

fig, ax = plt.subplots(1, 3, figsize=(15, 5))
ax[0].imshow(img, cmap='gray')
ax[0].set_title('Original')
ax[1].imshow(img_zg, cmap='gray')
ax[1].set_title(f'Cu zgomot (SNR: {snr_in:.2f} dB)')
ax[2].imshow(img_filt, cmap='gray')
ax[2].set_title(f'Filtrat (SNR: {snr_dup:.2f} dB)')
plt.tight_layout()
plt.savefig("ex3.pdf")
plt.show()