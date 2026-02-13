# Leggi tre numeri da input
num1 = int(input("Inserisci il primo numero: "))
num2 = int(input("Inserisci il secondo numero: ")) 
num3 = int(input("Inserisci il terzo numero: "))
# Controlla se la loro somma e un multiplo di 5 
if (num1 + num2 + num3) % 5 == 0:
    print("Ciao")
else:    print("Arrivederci")