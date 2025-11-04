'''
Parte 5 – Visualizzazioni con Matplotlib

1. Creare i seguenti grafici:
2. Grafico a barre: incasso totale per ogni negozio.
3. Grafico a torta: percentuale di incassi per ciascun prodotto.
4. Grafico a linee: andamento giornaliero degli incassi totali della catena.

Esempio parziale (grafico a barre):
import matplotlib.pyplot as plt
df.groupby("Negozio")["Incasso"].sum().plot(kind="bar")
plt.show()
'''
from Parte2 import df
import matplotlib.pyplot as plt
df.groupby("Negozio")["Incasso_tot"].sum().plot(kind="bar", figsize=(10,6))
plt.title("Incasso totale per ogni negozio")
plt.xlabel("Negozio")
plt.xticks(rotation=0)
plt.ylabel("Incasso, €")
plt.tight_layout()
plt.show()

incasso_prodotto = df.groupby("Prodotto")["Incasso_tot"].sum().sort_values(ascending=True)
incasso_prodotto.plot(kind="pie", figsize=(10,6), autopct="%1.0f%%", startangle=90)
plt.title("Percentuale di incassi per ciascun prodotto")
plt.ylabel("")
plt.tight_layout()
plt.show()

andamento = df.groupby("Data", sort=True)["Incasso_tot"].sum()
plt.figure(figsize=(14, 6))
andamento.plot(kind="line", marker='o')
plt.xticks(range(len(andamento)), andamento.index, rotation=90)
plt.title("Andamento giornaliero degli incassi totali della catena")
plt.xlabel("Data")
plt.ylabel("Incasso, €)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()