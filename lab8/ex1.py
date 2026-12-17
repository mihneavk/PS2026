import numpy as np
import matplotlib.pyplot as plt

# a
np.random.seed(42)
n = 1000
t = np.linspace(0, 10, n)
tr = 0.05 * t**2 + 0.2 * t + 1.0
f1 = 1.2
f2 = 3.5
sez = 1.5 * np.sin(2 * np.pi * f1 * t) + 0.8 * np.cos(2 * np.pi * f2 * t)
zg = np.random.normal(0, 0.3, n)
y = tr + sez + zg

fig, ax = plt.subplots(4, 1, figsize=(10, 8), sharex=True)
ax[0].plot(t, y)
ax[0].set_title("Seria de timp")
ax[1].plot(t, tr)
ax[1].set_title("Trend")
ax[2].plot(t, sez)
ax[2].set_title("Sezonalitate")
ax[3].plot(t, zg)
ax[3].set_title("Variatii mici")
ax[3].set_xlabel("Timp")
plt.tight_layout()
plt.show()

# b
yc = y - np.mean(y)
ac = np.correlate(yc, yc, mode="full")
ac = ac[n - 1:]
ac = ac / ac[0]
dec = np.arange(n)

plt.figure(figsize=(10, 4))
plt.plot(dec, ac)
plt.title("Vectorul de autocorelatie")
plt.xlabel("Decalaj")
plt.ylabel("Autocorelatie normalizata")
plt.grid(True)
plt.tight_layout()
plt.show()

# c
p = 20
nr_ant = 800
mat_y = np.array([y[i - p:i][::-1] for i in range(p, n)])
vec_y = y[p:]
coef, _, _, _ = np.linalg.lstsq(mat_y[:nr_ant - p], vec_y[:nr_ant - p], rcond=None)
pred = mat_y @ coef

plt.figure(figsize=(10, 4))
plt.plot(t, y, label="Original")
plt.plot(t[p:nr_ant], pred[:nr_ant - p], "--", label="Predictii antrenare")
plt.plot(t[nr_ant:], pred[nr_ant - p:], label="Predictii test")
plt.axvline(t[nr_ant], color="gray", linestyle=":")
plt.title(f"Model AR({p})")
plt.xlabel("Timp")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# d
val_p = [2, 5, 8, 12, 16, 20, 25, 30]
val_m = [40, 80, 120, 200, 300, 400]
st = 800
er_mat = np.zeros((len(val_p), len(val_m)))

for ip, pc in enumerate(val_p):
    mat_c = np.array([y[i - pc:i][::-1] for i in range(pc, n)])
    for im, m in enumerate(val_m):
        er = 0.0
        for k in range(st, n):
            x_ant = mat_c[k - pc - m:k - pc]
            y_ant = y[k - m:k]
            cf, _, _, _ = np.linalg.lstsq(x_ant, y_ant, rcond=None)
            pr = mat_c[k - pc] @ cf
            er += (y[k] - pr) ** 2
        er_mat[ip, im] = er / (n - st)

ip_opt, im_opt = np.unravel_index(np.argmin(er_mat), er_mat.shape)
p_opt = val_p[ip_opt]
m_opt = val_m[im_opt]
er_min = er_mat[ip_opt, im_opt]
print(f"p optim: {p_opt}, m optim: {m_opt}, MSE minim: {er_min:.4f}")

mc_opt = np.array([y[i - p_opt:i][::-1] for i in range(p_opt, n)])
pr_opt = np.zeros(n - st)
for j, k in enumerate(range(st, n)):
    x_ant = mc_opt[k - p_opt - m_opt:k - p_opt]
    y_ant = y[k - m_opt:k]
    cf, _, _, _ = np.linalg.lstsq(x_ant, y_ant, rcond=None)
    pr_opt[j] = mc_opt[k - p_opt] @ cf

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
img = ax[0].imshow(er_mat, aspect="auto", cmap="viridis")
ax[0].set_xticks(range(len(val_m)))
ax[0].set_xticklabels(val_m)
ax[0].set_yticks(range(len(val_p)))
ax[0].set_yticklabels(val_p)
ax[0].set_xlabel("Orizont m")
ax[0].set_ylabel("Ordin p")
ax[0].set_title("MSE pentru combinatii (p, m)")
fig.colorbar(img, ax=ax[0])

ax[1].plot(t[st:], y[st:], label="Original")
ax[1].plot(t[st:], pr_opt, "--", label=f"AR({p_opt}), m={m_opt}")
ax[1].set_title("Predictie la un pas cu parametri optimi")
ax[1].set_xlabel("Timp")
ax[1].set_ylabel("Valoare")
ax[1].legend()
ax[1].grid(True)
plt.tight_layout()
plt.show()