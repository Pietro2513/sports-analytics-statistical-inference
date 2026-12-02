## Sports Analytics: Analisi Descrittiva, Modellazione del Ritmo Offensivo e Statistica Inferenziale (Serie A)

Pipeline di Data Analysis e Statistica Inferenziale applicata a feed JSON di eventi calcistici della **Serie A (stagione 2024/2025)**. Il progetto combina visualizzazione spazio-temporale avanzata, modellazione del ritmo offensivo tramite **Regressione Lineare Segmentata** e validazione quantitativa tramite **Distribuzione di Poisson** e **test d'ipotesi Z-score** per distinguere i pattern tattici strutturali dalle anomalie della singola gara.

---

## Dataset

Lo studio utilizza feed temporali strutturati in formato **JSON**, composti da metadati di gara (`matchInfo`) e dall'array granulare di eventi (`liveData.event`). Ogni evento è descritto da tipologia (`typeId`), minuto di gioco (`timeMin`), squadra (`contestantId`), esito (`outcome`), coordinate spaziali sul terreno di gioco normalizzato `100 × 100` (`x, y`) e qualificatori contestuali (`qualifiers`, es. cross, lanci lunghi, calci piazzati).

L'analisi si articola su due livelli di granularità:
- **Caso di studio (Analisi Descrittiva):** match **Como vs Parma** (pareggio `1–1`, 535 passaggi riusciti per il Como contro 323 per il Parma).
- **Campione esteso (Analisi Inferenziale):** dataset di **32 partite** del Como (`n > 30`), utilizzato come riferimento stagionale per validare statisticamente le evidenze emerse dal singolo incontro.

---

## Pipeline e Metodologia

### 1. Analisi Esplorativa e Visualizzazione Spazio-Temporale
- **Volumi di gioco normalizzati:** confronto percentuale (*Grouped BarPlot*) tra possesso palla, tiri nello specchio e tiri fuori per valutare il peso relativo delle due squadre.
- **Analisi spaziale del possesso:** generazione di **Heatmap con Kernel Density Estimation (KDE)** e **istogrammi zonali 2D** (griglia `10 × 10` sul campo) per mappare baricentro, corridoi di sviluppo e penetrazione in area di rigore.
- **Analisi delle fasi di gioco e Diagramma di Pareto:** studio approfondito di fuorigioco zonali, falli, occasioni mancate, intercetti difensivi, calci piazzati (punizioni e corner) e tipologie di passaggio (evidenziando l'incidenza di *Long Ball* e *Throw-in*).
- **Match Momentum multivariato:** serie temporali integrate per analizzare le correlazioni tra picchi di possesso, passaggi offensivi chiave, calci piazzati, tiri in porta e gol.

### 2. Modellazione del Ritmo Offensivo
- **Densità della pressione offensiva:** stima continua dell'intensità offensiva lungo i 90 minuti tramite **densità Kernel Gaussiana**.
- **Regressione Lineare Segmentata (*Piecewise Linear Regression*):** modellazione dell'indice cumulativo delle occasioni offensive in funzione del tempo di gioco (`t ∈ [0, 90]`) per individuare i *breakpoint* tattici in cui la squadra modifica il proprio ritmo.
- **Validazione predittiva:** generazione di un dataset simulato suddiviso in *Training Set* e *Test Set* per testare la capacità del modello di generalizzare il trend offensivo su nuove partite.

### 3. Statistica Inferenziale e Verifica delle Ipotesi
- **Modellazione probabilistica:** rappresentazione delle frequenze di eventi per gara tramite **Distribuzione di Poisson**, con stima del parametro $\lambda$ mediante il **Metodo dei Momenti**.
- **Test d'ipotesi Z-score:** sfruttando il Teorema del Limite Centrale (`n = 32 > 30`), impostazione di test bilaterali su quattro eventi chiave (possesso palla, produzione offensiva, intercetti difensivi e falli) per verificare se la prestazione in *Como vs Parma* rispecchi lo stile strutturale della squadra o rappresenti un *outlier* statistico.

---

## Risultati Sperimentali

### 1. Sintesi dell'Analisi Descrittiva (*Como vs Parma*)
- **Illusione del dominio territoriale:** il Como registra oltre il 60% del volume di passaggi (535 riusciti) con forte concentrazione nella zona centrale e centro-destra della trequarti, ma le Heatmap e la griglia zonale mostrano una densità quasi nulla dentro l'area di rigore avversaria.
- **Strategie opposte, equilibrio reale:** il Parma adotta un baricentro basso con sviluppo sulle corsie esterne e difesa posizionale compatta; il *Match Momentum* e l'analisi dei calci piazzati confermano una sostanziale parità nella pericolosità effettiva, coerente con il pareggio finale (`1–1`).

### 2. Modellazione Predittiva del Ritmo Offensivo
- La regressione segmentata individua un **breakpoint strutturale al 25° minuto**, segnalando un cambio di ritmo tattico ricorrente del Como.
- Sul test set il modello registra un **coefficiente di determinazione negativo ($R^2 = -1{,}36$)**, dimostrando che l'elevata varianza inter-partita impedisce di prevedere il volume esatto di occasioni, pur confermando la stabilità del pattern temporale di cambio ritmo.

### 3. Verifica delle Ipotesi (Singolo Match vs Media su 32 Gare)

| Ipotesi / Metrica | Match Singolo ($k$) | Media Campionaria ($\bar{x}_n$) | Esito Test Z-score | Interpretazione Statistica |
| :--- | :---: | :---: | :---: | :--- |
| **1. Possesso Palla (Passaggi)** | `535` | `425,45` | **$H_0$ rifiutata** | Eccezione positiva (*outlier* superiore rispetto alla media) |
| **2. Produzione Offensiva (Occasioni)** | `3` | `32,03` | **$H_0$ rifiutata** | Eccezione negativa estrema (sterilità anomala nel match) |
| **3. Fase Difensiva (Intercetti)** | `17` | `24,94` | **$H_0$ rifiutata** | Volume difensivo statisticamente inferiore alla media strutturale |
| **4. Disciplina (Falli commessi)** | `14` | `13,35` | **$H_0$ accettata** | Comportamento disciplinare stabile e rappresentativo della stagione |

---

## Tecnologie utilizzate

| Area | Tecnologie |
| :--- | :--- |
| **Linguaggio** | Python |
| **Elaborazione Dati** | pandas, NumPy, JSON |
| **Statistica & Modellazione** | Statistica inferenziale (Distribuzione di Poisson, Metodo dei Momenti, Z-test), Regressione Lineare Segmentata, Kernel Density Estimation (KDE) |
| **Data Visualization** | Matplotlib, Seaborn (Heatmap, istogrammi 2D zonali, Diagramma di Pareto, Match Momentum, serie temporali) |
