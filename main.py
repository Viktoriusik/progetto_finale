import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# Parte 1
with open("vendite.csv", "w") as f:
    f.write("""Data,Negozio,Prodotto,Quantita,Prezzo_unitario
2023-09-01,Milano,Smartphone,5,499.99
2023-09-02,Roma,Laptop,3,899.50
2023-09-03,Napoli,TV,2,699.00
2023-09-04,Torino,Tablet,4,299.99
2023-09-05,Firenze,Cuffie,10,79.90
2023-09-06,Bologna,Smartwatch,6,149.99
2023-09-07,Genova,Smartphone,8,549.00
2023-09-08,Milano,Laptop,2,1049.00
2023-09-09,Roma,TV,3,799.99
2023-09-10,Napoli,Cuffie,12,69.90
2023-09-11,Torino,Tablet,5,329.00
2023-09-12,Firenze,Smartphone,7,479.99
2023-09-13,Bologna,Laptop,3,899.00
2023-09-14,Genova,Smartwatch,9,129.50
2023-09-15,Milano,TV,1,999.00
2023-09-16,Roma,Cuffie,15,59.99
2023-09-17,Napoli,Tablet,6,319.99
2023-09-18,Torino,Smartphone,4,499.00
2023-09-19,Firenze,Laptop,2,1149.99
2023-09-20,Bologna,Smartwatch,7,179.00
2023-09-21,Genova,Cuffie,9,89.00
2023-09-22,Milano,TV,2,749.50
2023-09-23,Roma,Smartphone,6,519.99
2023-09-24,Napoli,Laptop,1,999.00
2023-09-25,Torino,Tablet,8,299.00
2023-09-26,Firenze,Smartwatch,5,159.00
2023-09-27,Bologna,Cuffie,14,74.99
2023-09-28,Genova,TV,3,829.00
2023-09-29,Milano,Laptop,4,899.50
2023-09-30,Roma,Smartphone,9,459.99""")
# Parte 2
df = pd.read_csv("vendite.csv")
print(f"Le prime 5 righe:\n {df.head()}")
print(f"Il numero di righe: {df.shape[0]}\nIl numero di colonne: {df.shape[1]}")
print(f"Le informazioni generali:")
df.info()
# Parte 3
df["Incasso_tot"] = round(df["Quantita"] * df["Prezzo_unitario"], 2)
incasso_tot = df["Incasso_tot"].sum()
incasso_medio = df.groupby("Negozio")["Incasso_tot"].mean()
top3_prodotto = df.groupby("Prodotto")["Quantita"].sum().nlargest(3)
incasso_negozio_prodotto = df.groupby(["Negozio", "Prodotto"])["Incasso_tot"].mean()
print(f"L'incasso medio per negozio e prodotto:\n{incasso_negozio_prodotto.apply(lambda x: f"{x:.2f}€")}")
# Parte 4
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
# Parte 5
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
# Parte 6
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
df.to_csv("vendite_analizzate.csv", index=False)
# Parte 7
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

def top_n_prodotti(n):
    return df.groupby("Prodotto")["Incasso_tot"].sum().nlargest(n)