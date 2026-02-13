# 1. Chiediamo quante materie sono (così è più flessibile)
numero_materie = 5
somma_voti = 0

# 2. Usiamo il ciclo for
# range(5) genera i numeri da 0 a 4 (totale 5 giri)
for i in range(numero_materie):
    voto = float(input(f"Inserisci il voto della materia {i+1}: "))
    somma_voti += voto  # Aggiungiamo il voto alla somma totale

# 3. Calcolo finale fuori dal ciclo
media_totale = somma_voti / numero_materie

print(f"\n--- RISULTATO ---")
print(f"La tua media totale è: {media_totale:.2f}")

# Bonus: Condizione di promozione
if media_totale >= 6:
    print("Complimenti, sei promosso! 🎉")
else:
    print("Attenzione, sei rimandato. Devi studiare di più! 📚")