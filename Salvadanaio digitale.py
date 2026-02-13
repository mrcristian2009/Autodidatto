# Impostiamo l'obiettivo
obiettivo = float(input("Qual è il tuo obiettivo finale di risparmio? "))
saldo = 0

# Il ciclo continua finché non raggiungiamo l'obiettivo
while saldo < obiettivo:
    rimanente = obiettivo - saldo
    print(f"\nTi mancano ancora {rimanente:.2f} euro.")
    
    # Chiediamo quanto versare "questa volta"
    versamento = float(input("Quanto vuoi mettere nel salvadanaio oggi? "))
    
    # Aggiorniamo il saldo
    saldo += versamento
    print(f"Versamento ricevuto! Saldo attuale: {saldo:.2f} euro.")

print(f"\n--- OBIETTIVO RAGGIUNTO! ---")
print(f"Grandioso! Hai messo da parte {saldo:.2f} euro totali.")