# Calcolo dei acquisti fatti in negozzio con la promozione "compra 2 e paghi 1"

# Input
tablet=int(input("Quanti tablet vuoi comprare? "))
pc=int(input("Quanti pc vuoi comprare? "))

# Prezzi
prezzo_pc = 500
prezzo_tablet = 300

# Calcolo del totale sapendo che paghi 1 ogni 2 prodotti oppure quello piu caro se diversi
totale = 0
totale += (pc // 2) * prezzo_pc + (pc % 2) * prezzo_pc
totale += (tablet // 2) * prezzo_tablet + (tablet % 2) * prezzo_tablet
# Output
print("Il totale da pagare è: ", totale)


