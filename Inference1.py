import json
from collections import Counter

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import poisson


#verifica intensità del possesso palla utilizzando la logica simile della statistica descrittiva applicando Poisson per ottenere il lambda medio
#lamba= media campionaria con applicazione della stima puntuale partendo da un valore K che rappresenta il possesso di una singola partita

passaggi_partita=[]

partite={"Data/match_1_Como_vs_Juventus.json","Data/match_2_Inter_vs_Como.json","Data/match_3_Como_vs_Milan.json",
         "Data/match_4_Napoli_vs_Como.json","Data/match_5_Como_vs_Roma.json","Data/match_6_Lazio_vs_Como.json",
         "Data/match_7_Como_vs_Fiorentina.json","Data/match_8_Atalanta_vs_Como.json","Data/match_9_Como_vs_Bologna.json",
        "Data/match_10_Torino_vs_Como.json","Data/match_11_Como_vs_Genoa.json","Data/match_12_Udinese_vs_Como.json",
        "Data/match_13_Como_vs_Cagliari.json","Data/match_14_Empoli_vs_Como.json","Data/match_15_Como_vs_Lecce.json",
        "Data/match_16_Verona_vs_Como.json","Data/match_17_Como_vs_Monza.json","Data/match_18_Venezia_vs_Como.json",
        "Data/match_20_Juventus_vs_Como.json","Data/match_21_Como_vs_Inter.json","Data/match_22_Milan_vs_Como.json",
        "Data/match_23_Como_vs_Napoli.json","Data/match_24_Roma_vs_Como.json","Data/match_25_Como_vs_Lazio.json",
        "Data/match_26_Fiorentina_vs_Como.json","Data/match_27_Como_vs_Atalanta.json","Data/match_28_Bologna_vs_Como.json",
        "Data/match_29_Como_vs_Torino.json","Data/match_30_Genoa_vs_Como.json","Data/opta_matchevent1.json","Data/opta_matchevent2.json",
         }

def estra_possesso(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:
        dati = json.load(f)
        lista_eventi = dati.get("liveData", {}).get("event", [])

    passaggi=0

    for evento in lista_eventi:
        if evento.get("contestantId") == "6uzfw7ahyxg4wrrfxo5u7qt0n":
            if evento.get("typeId")==1 and evento.get("outcome")==1:
                passaggi+=1
    return passaggi

for partita in partite:
    passaggi_partita.append(estra_possesso(partita))

k=535
Lambda_Iniziale1=np.mean(k)
Lambda_medio_possesso=np.mean(passaggi_partita)

conteggio_frequenze = Counter(passaggi_partita)
max_val = max(passaggi_partita)
x_axis = np.arange(0, max_val + 10)


#calcoliamo la probabilità reale associata ad ogni frequenza
y_reale = [conteggio_frequenze[i] / len(passaggi_partita) for i in x_axis]

# C. Calcolo Probabilità Teoriche (La Poisson)
y_poisson =poisson.pmf(x_axis,Lambda_medio_possesso)
#generazione grafico
fig1, ax = plt.subplots(figsize=(12, 6))

# Barre Blu: Cosa è successo davvero
ax.bar(x_axis, y_reale, color='#1f77b4', alpha=0.6, label='Frequenza Osservata (Realtà)', edgecolor='black')

# Linea Rossa:distribuzione (Poisson)
ax.plot(x_axis, y_poisson, 'ro-', linewidth=2, label=f'Distribuzione Poisson ($\lambda$={Lambda_medio_possesso:.2f})')

prob_k = poisson.pmf(k, Lambda_medio_possesso)

ax.axvline(k, color='green', linestyle='--', linewidth=3, label=f'Match Singolo ($k$={k})')
# Aggiungiamo un pallino verde sul punto esatto della curva rossa
ax.scatter([k], [prob_k], color='green', s=100, zorder=5, edgecolors='black')
ax.set_title("Confronto validazione ipotesi possesso", fontsize=16, fontweight='bold')
ax.set_xlabel("Numero di Passaggi per Match")
ax.set_ylabel("Probabilità")
ax.legend()
ax.grid(axis='y', alpha=0.3)

#plt.tight_layout()
#plt.show()

falli_partita=[]
falli=0
#ipotesi verificata sui falli effettuati dal Como,partendo dal valore lambda
def estra_falli(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:
        dati = json.load(f)
        lista_eventi = dati.get("liveData", {}).get("event", [])

    falli = 0

    for evento in lista_eventi:
        if evento.get("contestantId") == "6uzfw7ahyxg4wrrfxo5u7qt0n":
            if evento.get("typeId")==4 and evento.get("outcome")==1:
                falli+=1
    return falli

for partita in partite:
    falli_partita.append(estra_falli(partita))

#valore parametro lamba singola partita
k=14

Lambda_k=np.mean(k)
Lambda_medio_falli=np.mean(falli_partita)

conteggio_frequenze = Counter(falli_partita)
max_val = max(falli_partita)
x_axis = np.arange(0, max_val + 10)


#calcoliamo la probabilità reale associata ad ogni frequenza
y_reale = [conteggio_frequenze[i] / len(falli_partita) for i in x_axis]

# C. Calcolo Probabilità Teoriche (La Poisson)
y_poisson =poisson.pmf(x_axis,Lambda_medio_falli)
#generazione grafico
fig2, ax = plt.subplots(figsize=(12, 6))

# Barre Blu: Cosa è successo davvero
ax.bar(x_axis, y_reale, color='#1f77b4', alpha=0.6, label='Frequenza Osservata (Realtà)', edgecolor='black')

# Linea Rossa:distribuzione (Poisson)
ax.plot(x_axis, y_poisson, 'ro-', linewidth=2, label=f'Distribuzione Poisson ($\lambda$={Lambda_medio_falli:.2f})')

prob_k = poisson.pmf(k, Lambda_medio_falli)

ax.axvline(k, color='green', linestyle='--', linewidth=3, label=f'Match Singolo ($k$={k})')
# Aggiungiamo un pallino verde sul punto esatto della curva rossa
ax.scatter([k], [prob_k], color='green', s=100, zorder=5, edgecolors='black')
ax.set_title("Confronto validazione ipotesi falli", fontsize=16, fontweight='bold')
ax.set_xlabel("Numero di falli per Match")
ax.set_ylabel("Probabilità")
ax.legend()
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()
