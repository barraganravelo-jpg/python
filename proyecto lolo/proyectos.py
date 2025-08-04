import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Cargar datos
df = pd.read_csv("Bitcoin_history_data.csv")

# Convertir fechas
df['Date'] = pd.to_datetime(df['Date'])
df['Days'] = (df['Date'] - df['Date'].min()).dt.days

# Correlación
corr = df[['Close', 'Open', 'High', 'Low', 'Volume', 'Days']].corr()

# Mapa de calor
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Matriz de correlación")
plt.show()