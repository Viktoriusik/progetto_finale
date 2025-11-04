'''
Parte 6 – Analisi Avanzata

1. Creare una nuova colonna Categoria che raggruppi i prodotti in grandi famiglie 
   (es. Smartphone e Laptop → Informatica, TV → Elettrodomestici).
2. Calcolare per ogni categoria:
3. incasso totale
4. quantità media venduta
5. Salvare il DataFrame aggiornato con le nuove colonne in un nuovo file vendite_analizzate.csv.
'''
from Parte2 import df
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