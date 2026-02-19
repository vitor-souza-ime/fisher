import numpy as np
import matplotlib.pyplot as plt

# ================================
# Função para calcular assimetria de Fisher manualmente
# γ1 = μ3 / σ^3
# ================================
def fisher_skewness(data):
    n = len(data)
    mean = np.mean(data)
    std = np.std(data, ddof=0)
    third_moment = np.mean((data - mean)**3)
    return third_moment / (std**3)


np.random.seed(42)

# ==========================================
# 1) Distribuição aproximadamente simétrica
# ==========================================
data_normal = np.random.normal(0, 1, 10000)
skew_normal = fisher_skewness(data_normal)

plt.figure()
plt.hist(data_normal, bins=50)
plt.title(f"Distribuição Normal\nAssimetria de Fisher = {skew_normal:.4f}")
plt.xlabel("Valores")
plt.ylabel("Frequência")
plt.show()

print("Assimetria (Normal):", skew_normal)


# ==========================================
# 2) Assimetria positiva
# ==========================================
data_positive = np.random.exponential(1, 10000)
skew_positive = fisher_skewness(data_positive)

plt.figure()
plt.hist(data_positive, bins=50)
plt.title(f"Assimetria Positiva (Exponencial)\nAssimetria de Fisher = {skew_positive:.4f}")
plt.xlabel("Valores")
plt.ylabel("Frequência")
plt.show()

print("Assimetria (Exponencial):", skew_positive)


# ==========================================
# 3) Assimetria negativa
# ==========================================
data_negative = -np.random.exponential(1, 10000)
skew_negative = fisher_skewness(data_negative)

plt.figure()
plt.hist(data_negative, bins=50)
plt.title(f"Assimetria Negativa (Exponencial Invertida)\nAssimetria de Fisher = {skew_negative:.4f}")
plt.xlabel("Valores")
plt.ylabel("Frequência")
plt.show()

print("Assimetria (Exponencial Invertida):", skew_negative)
