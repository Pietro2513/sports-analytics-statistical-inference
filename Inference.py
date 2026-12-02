import json
from collections import Counter

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import poisson


#lista per salvare i conteggi di ogni partita
intercetti_difensivi_como=[]


path_partite={"Data/match_1_Como_vs_Juventus.json","Data/match_2_Inter_vs_Como.json","Data/match_3_Como_vs_Milan.json",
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
#applicazione della distribuzione di Poisson per stimare la probabilità di azioni difensive del Como sulla base di ciò che è stato osservato
def estrazione_intercetti_difensivi(file):
    dati = pd.read_json(file)
    lista_eventi = dati.get("liveData", {}).get("event", [])

    # recuperiamo l'evento (clearance) insieme alle coordinate di campo per mostrare dove sono stati effettuati in relazione a una rappresentazione del campo di gioco

    # dizionario per memorizzare le coordinate rilevate
    difensive=0
    for evento in lista_eventi:
        if evento.get("contestantId") == "6uzfw7ahyxg4wrrfxo5u7qt0n":

            if evento.get("typeId") == 12 and evento.get("outcome") == 1:
                qualifiers = evento.get("qualifier", [])
                minuto=evento.get("timeMin")
                x=evento.get("x")

                if x < 35:
                   punch = any(q.get("qualifierId") == 128 for q in
                                qualifiers)  # escludiamo il qualificatore correlato all'intervento difensivo del portiere

                   if not punch:
                     difensive+=1

    return difensive
num_partite_conteggiate=0
for partita in path_partite:
   count=estrazione_intercetti_difensivi(partita)
   intercetti_difensivi_como.append(count)
   num_partite_conteggiate+=1
print(num_partite_conteggiate)

#intercetti singola partita
k=17
Lambda_Iniziale=np.mean(k)
Lambda_medio_azioni_difensive=np.mean(intercetti_difensivi_como)

conteggio_frequenze = Counter(intercetti_difensivi_como)
max_val = max(intercetti_difensivi_como)
x_axis = np.arange(0, max_val + 10)


#calcoliamo la probabilità reale associata ad ogni frequenza
y_reale = [conteggio_frequenze[i] / len(intercetti_difensivi_como) for i in x_axis]

# C. Calcolo Probabilità Teoriche (La Poisson)
y_poisson =poisson.pmf(x_axis,Lambda_medio_azioni_difensive)
#generazione grafico
fig, ax = plt.subplots(figsize=(12, 6))

# Barre Blu: Cosa è successo davvero
ax.bar(x_axis, y_reale, color='#1f77b4', alpha=0.6, label='Frequenza Osservata (Realtà)', edgecolor='black')

# Linea Rossa:distribuzione (Poisson)
ax.plot(x_axis, y_poisson, 'ro-', linewidth=2, label=f'Distribuzione Poisson ($\lambda$={Lambda_medio_azioni_difensive:.2f})')

prob_k = poisson.pmf(k, Lambda_medio_azioni_difensive)

ax.axvline(k, color='green', linestyle='--', linewidth=3, label=f'Match Singolo ($k$={k})')
# Aggiungiamo un pallino verde sul punto esatto della curva rossa
ax.scatter([k], [prob_k], color='green', s=100, zorder=5, edgecolors='black')
ax.set_title("Confronto validazione ipotesi difensiva", fontsize=16, fontweight='bold')
ax.set_xlabel("Numero di Intercetti in ogni Match")
ax.set_ylabel("Probabilità")
ax.legend()
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()

#k=17 #azioni difensive (clearance) singola partita

#applicazione Poisson anche per ottenere nuove informazioni sulle occasioni offensive effettuate dal Como sulla base di nuove partite
occ_offensive_como=[]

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
#zone specifiche offensive
ZoneAreaOffensivaComo={"16":0,"17":0,"18":0,"60":0,"61":0,"62":0,"63":0,"64":0,"65":0,"66":0,"67":0,"68":0,"69":0}

#estrapolazione eventi collegati ad occasioni offensive(es. miss (13) escludere qualif. (blocked X(146/147),defensive(467)),post(defensive 1 vs 1(467),))
#effettuiamo il conteggio di eventi in base soprattutto alla costante temporale (minuti)

def extra_off(nomefile):
 with open(nomefile, 'r', encoding='utf-8') as f:
    dati = json.load(f)
    lista_eventi = dati.get("liveData", {}).get("event", [])
    offensive=0
    for evento in lista_eventi:
        if evento.get("contestantId")== "6uzfw7ahyxg4wrrfxo5u7qt0n":
            if evento.get("typeId")==13 and evento.get("outcome")==1:   #evento miss
                qualifiers = evento.get("qualifier", [])
                blockedx=any(q.get("qualifierId")==146 for q in qualifiers)
                blockedy=any(q.get("qualifierId")==147 for q in qualifiers)
                defensive=any(q.get("qualifierId")==467 for q in qualifiers)
                minuto=evento.get("timeMin")
                if not blockedx and not blockedy:
                    for q in qualifiers:
                        if str(q.get("qualifierId")) in ZoneAreaOffensivaComo:
                          offensive+=1
                elif not defensive:
                    for q in qualifiers:
                        if str(q.get("qualifierId")) in ZoneAreaOffensivaComo:
                          offensive+=1


            elif evento.get("typeId")==14 and evento.get("outcome")==1: #evento post (tiro verso la porta)
                qualifiers = evento.get("qualifier", [])

                defensive=any(q.get("qualifierId")==467 for q in qualifiers)
                minuto=evento.get("timeMin")
                if not defensive:
                    for q in qualifiers:
                        if str(q.get("qualifierId")) in ZoneAreaOffensivaComo:
                            offensive+=1
    return offensive

for match in partite:
    count=extra_off(match)
    occ_offensive_como.append(count)

#occasioni offensive singola partita
k=3
Lambda_Iniziale1=np.mean(k)
Lambda_medio_azioni_offensive=np.mean(occ_offensive_como)

conteggio_frequenze = Counter(occ_offensive_como)
max_val = max(occ_offensive_como)
x_axis = np.arange(0, max_val + 10)


#calcoliamo la probabilità reale associata ad ogni frequenza
y_reale = [conteggio_frequenze[i] / len(occ_offensive_como) for i in x_axis]

# C. Calcolo Probabilità Teoriche (La Poisson)
y_poisson =poisson.pmf(x_axis,Lambda_medio_azioni_offensive)
#generazione grafico
fig1, ax = plt.subplots(figsize=(12, 6))

# Barre Blu: Cosa è successo davvero
ax.bar(x_axis, y_reale, color='#1f77b4', alpha=0.6, label='Frequenza Osservata (Realtà)', edgecolor='black')

# Linea Rossa:distribuzione (Poisson)
ax.plot(x_axis, y_poisson, 'ro-', linewidth=2, label=f'Distribuzione Poisson ($\lambda$={Lambda_medio_azioni_offensive:.2f})')

prob_k = poisson.pmf(k, Lambda_medio_azioni_offensive)

ax.axvline(k, color='green', linestyle='--', linewidth=3, label=f'Match Singolo ($k$={k})')
# Aggiungiamo un pallino verde sul punto esatto della curva rossa
ax.scatter([k], [prob_k], color='green', s=100, zorder=5, edgecolors='black')
ax.set_title("Confronto validazione ipotesi offensiva", fontsize=16, fontweight='bold')
ax.set_xlabel("Numero di Intercetti in ogni Match")
ax.set_ylabel("Probabilità")
ax.legend()
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()



