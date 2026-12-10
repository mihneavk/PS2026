import numpy as np
import matplotlib.pyplot as plt

dim = 128
axa = np.linspace(0, 1, dim, endpoint=False)
n1, n2 = np.meshgrid(axa, axa, indexing='ij')

def afis_per(img, spec, titlu):
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].imshow(img, cmap='gray')
    ax[0].set_title(titlu + ' - Imagine')
    spec_db = 20 * np.log10(np.abs(spec) + 1e-12)
    im = ax[1].imshow(spec_db, cmap='viridis')
    ax[1].set_title(titlu + ' - Spectru (dB)')
    plt.colorbar(im, ax=ax[1])
    plt.tight_layout()
    plt.show()

img1 = np.sin(2 * np.pi * n1 + 3 * np.pi * n2)
spec1 = np.fft.fft2(img1)
afis_per(img1, spec1, 'sin(2pi*n1 + 3pi*n2)')

img2 = np.sin(4 * np.pi * n1) + np.cos(6 * np.pi * n2)
spec2 = np.fft.fft2(img2)
afis_per(img2, spec2, 'sin(4pi*n1) + cos(6pi*n2)')

spec3 = np.zeros((dim, dim), dtype=complex)
spec3[0, 5] = spec3[0, dim - 5] = 1
img3 = np.fft.ifft2(spec3).real
afis_per(img3, spec3, 'Y[0,5] = Y[0,N-5] = 1')

spec4 = np.zeros((dim, dim), dtype=complex)
spec4[5, 0] = spec4[dim - 5, 0] = 1
img4 = np.fft.ifft2(spec4).real
afis_per(img4, spec4, 'Y[5,0] = Y[N-5,0] = 1')

spec5 = np.zeros((dim, dim), dtype=complex)
spec5[5, 5] = spec5[dim - 5, dim - 5] = 1
img5 = np.fft.ifft2(spec5).real
afis_per(img5, spec5, 'Y[5,5] = Y[N-5,N-5] = 1')