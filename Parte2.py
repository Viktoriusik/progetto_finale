'''
Parte 2 – Importazione con Pandas

1. Importare il file CSV in un DataFrame Pandas e stampare:
2. le prime 5 righe (head())
3. il numero di righe e colonne (shape)
4. le informazioni generali (info())
'''
import pandas as pd
df = pd.read_csv("vendite.csv")
print(f"Le prime 5 righe:\n {df.head()}")
print(f"Il numero di righe: {df.shape[0]}\nIl numero di colonne: {df.shape[1]}")
print(f"Le informazioni generali:")
df.info()