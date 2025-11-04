'''
Parte 1 – Dataset di base

1. Creare un file CSV chiamato vendite.csv con almeno 30 righe che contenga le seguenti colonne:
2. Data (formato YYYY-MM-DD)
3. Negozio (stringa: es. Milano, Roma, Napoli…)
4. Prodotto (stringa: es. Smartphone, Laptop, TV…)
5. Quantità (intero)
6. Prezzo_unitario (float)

Esempio riga:
2023-09-01, Milano, Smartphone, 5, 499.99
'''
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