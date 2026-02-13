#inserisci valore N
N = int(input("Inserisci un numero"))

#Dato un numero N, in output stampa soltano i numeri pari da 1 a N (compreso N se è pari) e la loro somma totale.
somma = 0
for i in range(1, N+1):
    if i % 2 == 0:
        print(i)
        somma += i
print("La somma totale dei numeri pari è:", somma)
