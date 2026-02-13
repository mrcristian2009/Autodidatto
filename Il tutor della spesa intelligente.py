 #Chiedi il nome dell'utente
nome = input("Ciao! Come ti chiami? ")
print(f"Piacere di conoscerti, {nome}! Sono il tuo tutor della spesa intelligente. Insieme, impareremo a fare acquisti in modo più consapevole e risparmiare denaro.")
#Chiedi al utente quanti soldi ha a disposizione 
budget = float(input("Per iniziare, quanti soldi hai a disposizione per la tua spesa? "))
print(f"Perfetto, {nome}! Con un budget di {budget} euro, possiamo pianificare una spesa intelligente. Ecco alcuni consigli per aiutarti a risparmiare:")
#Chiedi il nome e il pprezzo di due prodotti che l'utente vuole acquistare
prodotto1 = input("Qual è il primo prodotto che vuoi acquistare? ")
prezzo1 = float(input(f"Quanto costa {prodotto1}? "))
prodotto2 = input("Qual è il secondo prodotto che vuoi acquistare? ")
prezzo2 = float(input(f"Quanto costa {prodotto2}? "))
#Verifica se il totale dei due prodotti e minore o uguale al budget
totale = prezzo1 + prezzo2
if totale <= budget:
    print(f"Fantastico! Il totale dei tuoi acquisti è {totale} euro, che rientra nel tuo budget. Buona spesa, {nome}!")
else:    print(f"Attenzione, {nome}! Il totale dei tuoi acquisti è {totale} euro, che supera il tuo budget di {budget} euro. Potresti voler riconsiderare i tuoi acquisti o cercare alternative più economiche.")
