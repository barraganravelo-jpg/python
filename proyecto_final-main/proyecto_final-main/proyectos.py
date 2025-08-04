# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

# # Cargar datos
# df = pd.read_csv("Bitcoin_history_data.csv")

# # Convertir fechas
# df['Date'] = pd.to_datetime(df['Date'])
# df['Days'] = (df['Date'] - df['Date'].min()).dt.days

# # Correlación
# corr = df[['Close', 'Open', 'High', 'Low', 'Volume', 'Days']].corr()

# # Mapa de calor
# sns.heatmap(corr, annot=True, cmap='coolwarm')
# plt.title("Matriz de correlación")
# plt.show()

#---------------------------------------------------------------------------------#

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pygam import LinearGAM, s
from sklearn.metrics import mean_squared_error

# Leer CSV
df = pd.read_csv("Bitcoin_history_data.csv")

# Convertir la fecha a datetime y días desde el inicio
df['Date'] = pd.to_datetime(df['Date'])
df['Days'] = (df['Date'] - df['Date'].min()).dt.days

# Variables predictoras: Days y Volume
X = df[['Days', 'Volume']].values

# Variables a predecir
y_high = df['High'].values
y_low = df['Low'].values

# Ajustar modelos GAM
gam_high = LinearGAM(s(0) + s(1)).gridsearch(X, y_high)
gam_low = LinearGAM(s(0) + s(1)).gridsearch(X, y_low)


# Generar predicciones para los próximos 30 días
last_day = df['Days'].max()
last_volume = df['Volume'].iloc[-1]  # usaremos el último volumen como estimación

# Crear 30 nuevos días con el mismo volumen (aproximación)
future_days = np.arange(last_day + 1, last_day + 99)
future_volume = np.full_like(future_days, fill_value=last_volume)
future_X = np.column_stack((future_days, future_volume))

# Predicciones
pred_high = gam_high.predict(future_X)
pred_low = gam_low.predict(future_X)

# Graficar
plt.figure(figsize=(12, 6))

# Históricos
plt.plot(df['Date'], y_high, label='High histórico', color='orange', alpha=0.6)
plt.plot(df['Date'], y_low, label='Low histórico', color='blue', alpha=0.6)

# Futuras fechas
future_dates = pd.date_range(start=df['Date'].iloc[-1] + pd.Timedelta(days=1), periods=98)

# Predicciones futuras
plt.plot(future_dates, pred_high, label='Predicción High', color='red', linestyle='--')
plt.plot(future_dates, pred_low, label='Predicción Low', color='green', linestyle='--')

# Configuración del gráfico
plt.title("Predicción futura de High y Low con GAM")
plt.xlabel("Fecha")
plt.ylabel("Precio")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Predicciones sobre los datos reales (no futuros)
pred_high_actual = gam_high.predict(X)
pred_low_actual = gam_low.predict(X)

# Error cuadrático medio
rmse_high = mean_squared_error(y_high, pred_high_actual, squared=False)
rmse_low = mean_squared_error(y_low, pred_low_actual, squared=False)

print(f"RMSE High: {rmse_high:.2f}")
print(f"RMSE Low: {rmse_low:.2f}")


