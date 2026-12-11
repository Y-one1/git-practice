import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 5, 100)

fig, ax = plt.subplots(figsize=(8, 6))

ax.plot(
    x, np.sin(x)**2 - np.cos(x), lw=2, color='red', label='signal'
)

ax.plot(
    x, np.cos(x)**2 - np.sin(x), lw=2, ls='--', color='blue', label='new_signal' 
)

ax.axhline(
    y=0, color='grey', alpha=0.75
)

ax.set_title('Сигнал из космоса', fontsize=14, fontweight='bold')
ax.set_xlabel(r'$t$', fontsize=12)
ax.set_xlabel(r'$t$', fontsize=12)

ax.grid(alpha=0.4, color='black')
ax.legend()

plt.show()