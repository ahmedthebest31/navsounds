# navSounds

navSounds è un componente aggiuntivo per NVDA che riproduce un suono mentre ci si sposta e mentre si scrive: uno diverso per ogni tipo di elemento su cui ci si ferma, e un suono di tastiera per ogni tasto. Entrambi si possono cambiare.

## Informazioni sul componente

L'idea viene dal componente abbandonato "objsounds" di Tyler Spivey. Non veniva aggiornato da tempo, quindi questo componente porta avanti l'idea e resta al passo con NVDA.

Creato da Ahmed Samy (AhmedTheBest), ahmedthebest31@gmail.com, con il contributo di mesteranas.

- [GitHub](https://github.com/ahmedthebest31/navsounds)
- [Donazioni](https://www.paypal.me/ahmedthebest31)

## Funzioni

- Un suono per il ruolo e lo stato dell'elemento su cui ci si ferma: pulsanti, link, intestazioni, caselle di controllo, voci di elenco e altri.
- Suoni di tastiera durante la scrittura, con il pacchetto scelto.
- Una pagina di impostazioni per i pacchetti, il volume e le altre opzioni.
- I pacchetti personali si importano da un file .zip.
- Altri pacchetti si scaricano dal negozio dei suoni.
- Funziona da NVDA 2019.3, su Windows.

## La scorciatoia

NVDA+alt+n attiva e disattiva i suoni degli oggetti. Due pressioni cambiano i suoni di scrittura e lasciano quelli degli oggetti come sono.

Un altro tasto si assegna dal menu NVDA, Preferenze, Gesti di input, suoni di navigazione.

## Impostazioni

Dal menu NVDA, Preferenze, Impostazioni, suoni di navigazione.

- Il pacchetto di suoni per gli elementi e quello per la scrittura, ognuno con un pulsante per ascoltarlo.
- Il volume.
- Se il ruolo e lo stato dell'elemento vengono annunciati insieme al suono.
- I suoni al passaggio del mouse, e quanto aspettare prima di riprodurli.
- Se i suoni di navigazione si sentono anche spostandosi con le frecce.
- Se i suoni di scrittura si limitano ai campi di testo.
- Pulsanti per aprire il negozio, importare un pacchetto da un .zip e aprire la cartella dei pacchetti importati o quella dei suoni inclusi.

## Pacchetti di suoni

Un pacchetto è una cartella di file wav: un suono per ogni tipo di elemento, oppure un insieme di suoni di tastiera. Il componente ne include diversi.

- Per averne altri, apri il [negozio dei suoni](https://ahmedthebest31.github.io/navsounds/store/) e scaricane uno, oppure premi il pulsante del negozio nelle impostazioni.
- Per installarlo, premi "importa tema di suoni..." nelle impostazioni, scegli il .zip scaricato, indica che tipo di suoni contiene, poi seleziona il nuovo pacchetto nell'elenco e salva.
- Un pacchetto importato resta nella cartella di configurazione di NVDA, quindi rimane anche dopo un aggiornamento del componente.

## Installazione

Se NVDA è installato sul computer:

1. Scarica l'ultima versione dalla pagina delle [versioni](https://github.com/ahmedthebest31/navsounds/releases/).
2. Apri il file scaricato e conferma l'installazione.
3. NVDA si riavvia da solo e navSounds è pronto.

Se usi una copia portatile di NVDA:

1. Scarica l'ultima versione dalla pagina delle [versioni](https://github.com/ahmedthebest31/navsounds/releases/).
2. Apri NVDA.
3. Menu NVDA, Strumenti, Gestisci componenti aggiuntivi.
4. Premi Installa e scegli il file scaricato.
5. Riavvia NVDA.

Per sapere cosa cambia in una nuova versione, guarda la pagina delle versioni su GitHub o la sezione "Novità" della finestra di aggiornamento che NVDA mostra quando un aggiornamento è disponibile.

## Contribuire

Segnalazioni, idee e richieste di modifica sono benvenute su [GitHub](https://github.com/ahmedthebest31/navsounds). Un grazie particolare a [mesteranas](https://github.com/mesteranas/) per il suo lavoro su questo componente.
