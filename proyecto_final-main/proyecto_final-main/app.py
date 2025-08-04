
import numpy as np
import matplotlib.pyplot as plt
from pygam import LinearGAM, s
import pandas as pd

# Leer el CSV
df = pd.read_csv("Bitcoin_history_data.csv")
# Mostrar primeras filas
print(df.head())

# Ajustar GAM (con un solo término suavizado)
gam = LinearGAM(s(0)).fit(X, y)
# Predicciones

XX = np.linspace(0, 10, 500)
pred = gam.predict(XX)

plt.figure(figsize=(8, 5))
plt.scatter(X, y, facecolor='gray', edgecolors='k', label='Datos')
plt.plot(XX, pred, color='red', linewidth=2, label='GAM ajustado')
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Ajuste de GAM")
plt.legend()
plt.show()
