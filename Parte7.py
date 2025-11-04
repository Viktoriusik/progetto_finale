'''
Parte 7 – Estensioni (per i più bravi)

1. Creare un grafico combinato: incasso medio per categoria (grafico a barre) + linea della quantità media venduta.
2. Creare una funzione top_n_prodotti(n) che restituisca i n prodotti più venduti in termini di incasso totale.
'''
from Parte2 import df
from Parte6 import categoria
import matplotlib.pyplot as plt

print(df["Prodotto"].unique())
# Smartphone, Laptop, TV, Tablet, Cuffie, Smartwatch
categoria = {
    'Smartphone': 'Informatica',
    'Laptop': 'Informatica',
    'Tablet': 'Informatica',
    'TV': 'Elettronica',
    'Cuffie': 'Audio',
    'Smartwatch': 'Wearable'
}
df["Categoria"] = df["Prodotto"].map(categoria)
incasso_tot_categoria = df.groupby("Categoria")["Incasso_tot"].sum()
quantita_media_categoria = df.groupby("Categoria")["Quantita"].mean()
df.to_csv("vendite_analizzate.csv")

incasso_medio_categoria = df.groupby("Categoria")["Incasso_tot"].mean()
fig, ax1 = plt.subplots(figsize=(8,5))
plt.title("Grafico combinato")
ax1.bar(incasso_medio_categoria.index, incasso_medio_categoria.values, color='skyblue')
ax1.set_xlabel("Categoria")
ax1.set_ylabel("Incasso medio, €")
ax2 = ax1.twinx()
ax2.plot(quantita_media_categoria.index, quantita_media_categoria.values, color='orange', marker='o')
ax2.set_ylabel("Quantità media")
fig.tight_layout()
plt.show()

# 2. Creare una funzione top_n_prodotti(n) che restituisca i n prodotti più venduti in termini di incasso totale.
def top_n_prodotti(n):
    return df.groupby("Prodotto")["Incasso_tot"].sum().nlargest(n)