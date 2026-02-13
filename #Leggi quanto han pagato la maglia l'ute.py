#Leggi quanto han pagato la maglia l'utente
prezzo_maglia = float(input("Quanto hai pagato la maglia? "))
#Chiedi prezzo iniziale
prezzo_iniziale = float(input("Quanto costava la maglia quando l'hai comprata? "))
#Calcola lo sconto e mettilo in output 
sconto = prezzo_iniziale - prezzo_maglia
print("Hai risparmiato", sconto, "euro!")
