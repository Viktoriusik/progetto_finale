'''
Parte 4 – Uso di NumPy

1. Estrarre la colonna Quantità come array NumPy e calcolare:
2. media, minimo, massimo e deviazione standard
3. percentuale di vendite sopra la media

Esempio parziale:
import numpy as np
q = df["Quantità"].to_numpy()
media = np.mean(q)
massimo = np.max(q)

1. Creare un array NumPy 2D che contenga solo Quantità e Prezzo_unitario e calcolare per ogni riga l’incasso. 
   Confrontare i risultati con la colonna Incasso del DataFrame per verificarne la correttezza.
'''
from Parte2 import df
import numpy as np
import pandas as pd
q = df["Quantita"].to_numpy()
media = np.mean(q)
minimo = np.min(q)
massimo = np.max(q)
deviazione_standard = np.std(q)
sopra_media = np.sum(q > media)
percentuale = sopra_media / len(q) * 100
array2D = df[["Quantita", "Prezzo_unitario"]].to_numpy()
incasso = array2D[:, 0] * array2D[:, 1]
confronto = np.allclose(incasso, df["Incasso_tot"])
print(confronto)