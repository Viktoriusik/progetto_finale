'''
Parte 3 – Elaborazioni con Pandas

1. Aggiungere una colonna Incasso calcolata come Quantità * Prezzo_unitario.
2. Calcolare con Pandas:
3. l’incasso totale di tutta la catena
4. l’incasso medio per negozio
5. i 3 prodotti più venduti (in termini di quantità totale)
6. Raggruppare i dati per Negozio e Prodotto e mostrare l’incasso medio.
'''
from Parte2 import df
import pandas as pd
df["Incasso_tot"] = round(df["Quantita"] * df["Prezzo_unitario"], 2)
incasso_tot = df["Incasso_tot"].sum()
incasso_medio = df.groupby("Negozio")["Incasso_tot"].mean()
top3_prodotto = df.groupby("Prodotto")["Quantita"].sum().nlargest(3)
incasso_negozio_prodotto = df.groupby(["Negozio", "Prodotto"])["Incasso_tot"].mean()
print(f"L'incasso medio per negozio e prodotto:\n{incasso_negozio_prodotto.apply(lambda x: f"{x:.2f}€")}")