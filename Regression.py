
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.optimize import curve_fit
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score


def estrazione_partita(nome_file):
  with open(nome_file, 'r', encoding='utf-8') as f:
   dati = json.load(f)

    # Ora 'dati' è un dizionario Python normale, quindi il tuo codice sotto funziona perfettamente
  lista_eventi = dati.get("liveData", {}).get("event", [])

  zone_area_offensiva_como = {"16": 0, "17": 0, "18": 0, "60": 0, "61": 0, "62": 0, "63": 0, "64": 0, "65": 0, "66": 0,
                           "67": 0, "68": 0, "69": 0}

  # estrapoliamo le coordinate di eventi che rappresentano le occasioni offensive create in base alle diverse zone attaccate da una squadra
  coordinate_x_como = np.zeros(100)

  occasione_offensiva_como = 0

  for evento in lista_eventi:
    if evento.get("contestantId") == "6uzfw7ahyxg4wrrfxo5u7qt0n":
      if evento.get("typeId") == 13 and evento.get("outcome") == 1:  # evento miss
        qualifiers = evento.get("qualifier", [])
        blocked_x = any(q.get("qualifierId") == 146 for q in qualifiers)
        blocked_y = any(q.get("qualifierId") == 147 for q in qualifiers)
        defensive = any(q.get("qualifierId") == 467 for q in qualifiers)

        if not blocked_x and not blocked_y:
          for q in qualifiers:
            if str(q.get("qualifierId")) in zone_area_offensiva_como:  # verifica delle zone specifiche offensive per salvare le coordinate correlate
              minute = evento.get("timeMin")
              coordinate_x_como[minute] += 1
        elif not defensive:
          for q in qualifiers:
            if str(q.get("qualifierId")) in zone_area_offensiva_como:
              minute=evento.get("timeMin")
              coordinate_x_como[minute]+=1

      elif evento.get("typeId") == 14 and evento.get("outcome") == 1:  # evento post
        qualifiers = evento.get("qualifier", [])

        defensive = any(q.get("qualifierId") == 467 for q in qualifiers)

        if not defensive:
          for q in qualifiers:
            if str(q.get("qualifierId")) in zone_area_offensiva_como:
              minute = evento.get("timeMin")
              coordinate_x_como[minute] += 1


  y_curva_regression=np.cumsum(coordinate_x_como)

  return y_curva_regression

dizionario=[]

#richiamo funzione per definizione curva su evento della partita specifica
curva=estrazione_partita("Data/match_1_Como_vs_Juventus.json")
dizionario.append(curva)

curva1=estrazione_partita("Data/match_2_Inter_vs_Como.json")
dizionario.append(curva1)

curva2=estrazione_partita("Data/match_3_Como_vs_Milan.json")
dizionario.append(curva2)

curva3=estrazione_partita("Data/match_4_Napoli_vs_Como.json")
dizionario.append(curva3)

curva4=estrazione_partita("Data/match_5_Como_vs_Roma.json")
dizionario.append(curva4)

curva5=estrazione_partita("Data/match_6_Lazio_vs_Como.json")
dizionario.append(curva5)

curva6=estrazione_partita("Data/match_7_Como_vs_Fiorentina.json")
dizionario.append(curva6)

curva7=estrazione_partita("Data/match_8_Atalanta_vs_Como.json")
dizionario.append(curva7)

curva8=estrazione_partita("Data/match_9_Como_vs_Bologna.json")
dizionario.append(curva8)

curva9=estrazione_partita("Data/match_10_Torino_vs_Como.json")
dizionario.append(curva9)

curva10=estrazione_partita("Data/match_11_Como_vs_Genoa.json")
dizionario.append(curva10)

curva11=estrazione_partita("Data/match_12_Udinese_vs_Como.json")
dizionario.append(curva11)

curva12=estrazione_partita("Data/match_13_Como_vs_Cagliari.json")
dizionario.append(curva12)

curva13=estrazione_partita("Data/match_14_Empoli_vs_Como.json")
dizionario.append(curva13)

curva14=estrazione_partita("Data/match_15_Como_vs_Lecce.json")
dizionario.append(curva14)

curva15=estrazione_partita("Data/match_16_Verona_vs_Como.json")
dizionario.append(curva15)

curva16=estrazione_partita("Data/match_17_Como_vs_Monza.json")
dizionario.append(curva16)

curva17=estrazione_partita("Data/match_18_Venezia_vs_Como.json")
dizionario.append(curva17)

curva18=estrazione_partita("Data/match_20_Juventus_vs_Como.json")
dizionario.append(curva18)

curva19=estrazione_partita("Data/match_21_Como_vs_Inter.json")
dizionario.append(curva19)

curva20=estrazione_partita("Data/match_22_Milan_vs_Como.json")
dizionario.append(curva20)

curva21=estrazione_partita("Data/match_23_Como_vs_Napoli.json")
dizionario.append(curva21)

curva22=estrazione_partita("Data/match_24_Roma_vs_Como.json")
dizionario.append(curva22)

curva23=estrazione_partita("Data/match_25_Como_vs_Lazio.json")
dizionario.append(curva23)

curva24=estrazione_partita("Data/match_26_Fiorentina_vs_Como.json")
dizionario.append(curva24)

curva25=estrazione_partita("Data/match_27_Como_vs_Atalanta.json")
dizionario.append(curva25)

curva26=estrazione_partita("Data/match_28_Bologna_vs_Como.json")
dizionario.append(curva26)

curva27=estrazione_partita("Data/match_29_Como_vs_Torino.json")
dizionario.append(curva27)

curva28=estrazione_partita("Data/match_30_Genoa_vs_Como.json")
dizionario.append(curva28)

curva29=estrazione_partita("Data/opta_matchevent.json")
dizionario.append(curva29)

curva29=estrazione_partita("Data/opta_matchevent1.json")
dizionario.append(curva29)

curva29=estrazione_partita("Data/opta_matchevent2.json")
dizionario.append(curva29)



dataframe= pd.DataFrame(dizionario)
n_samples = len(dataframe)

train_set, test_set = train_test_split(dataframe, test_size=0.30, random_state=42)

#calcoliamo la curva media dai dati di addestramento
y_train_mean = np.mean(train_set, axis=0)
x_minutes =np.arange(100)


def piecewise_linear(x, x0, y0, k1, k2):
  return np.piecewise(x, [x < x0, x >= x0],
                      [lambda x: k1 * x + y0 - k1 * x0,
                       lambda x: k2 * x + y0 - k2 * x0])

#si fitta la curva media per l'addestramento per applicazione del metodo piecewise così da identificare i parametri caratterizanti
try:
  p0 = [50, np.mean(y_train_mean), 0.5, 0.5]
  p_opt, _ =curve_fit(piecewise_linear, x_minutes, y_train_mean, p0=p0)
  x0_learn, y0_learn, k1_learn, k2_learn = p_opt

  print("\n--- MODELLO APPRESO ---")
except:
    print("Errore nel fitting del modello.")
    exit()

#test sulle restanti nuove partite
y_test_mean = np.mean(test_set, axis=0)
y_pred_model = piecewise_linear(x_minutes, *p_opt)


#calcolo del coefficiente di determinazione,ovvero quanto il modello riesce a stimare bene le partite nuove
r2 = r2_score(y_test_mean, y_pred_model)

fig, ax = plt.subplots(figsize=(12, 7))

# 1. Plot di tutte le partite reali (sfondo grigio) per mostrare la varianza
for row in dataframe.values:
    ax.plot(x_minutes, row, color='gray', alpha=0.1)

# 2. Media del Training Set (Blu,curva appresa dal modello)
ax.plot(x_minutes, y_train_mean, color='#1f77b4', linewidth=2, linestyle='--', label='Media Training (Osservazione)')

# 3. Media del Test Set (verde,la stima del modello)
ax.scatter(x_minutes, y_test_mean, color='green', s=20, alpha=0.6, label='Media Test (Validazione)')

# 4. Il Modello Matematico Appreso (curva media rossa)
ax.plot(x_minutes, y_pred_model, color='red', linewidth=3, label=f'Modello Predittivo (R²={r2:.2f})')
ax.axvline(x0_learn, color='red', linestyle='--', alpha=0.5, label=f'Breakpoint Appreso: {int(x0_learn)}\'')

ax.set_title(f"Analisi Predittiva del Ritmo Partita:Como", fontsize=16, fontweight='bold')
ax.set_xlabel("Minuti di Gioco")
ax.set_ylabel("Occasioni Cumulative")
ax.legend()
ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()