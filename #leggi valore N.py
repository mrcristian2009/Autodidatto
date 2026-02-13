#leggi valore N
N = int(input("Inserisci un numero intero: "))

#manda in output i multipli di 3 compresi tra 0 e valore N
print("I multipli di 3 compresi tra 0 e", N, "sono:")
for i in range(0, N+1):
    if i % 3 == 0:
        print(i)






