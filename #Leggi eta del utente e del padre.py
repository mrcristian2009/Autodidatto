#Leggi eta del utente e del padre 
eta_utente = int(input("Quanti anni hai? "))
eta_padre = int(input("Quanti anni ha tuo padre? "))
#Calcola la differenza di eta
differenza_eta = eta_padre - eta_utente
#Calcola se la differenza e un multiplo di 5
if differenza_eta % 5 == 0:
    print("Ciao")
else:
    print("Arrivederci")