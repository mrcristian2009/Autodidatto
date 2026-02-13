# Calcolo del costo totale per un biglietto al cinema

# Input
adulti = int(input("Numero di adulti: "))
minori = int(input("Numero di minori di 14 anni: "))

# Prezzi
prezzo_adulto = 8
prezzo_minore = 4

# Calcolo del totale
totale = (adulti * prezzo_adulto) + (minori * prezzo_minore)

# Output
print(f"Costo totale: {totale} euro")