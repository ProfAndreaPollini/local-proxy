# Guida all'uso di Local Proxy

Benvenuto/a! Questo breve tutorial ti guiderà nell'utilizzo dell'applicazione Local Proxy, un piccolo strumento che ti permetterà di navigare ed utilizzare i servizi di rete senza intoppi.

---

## 1. Dove trovare l'applicazione
L'applicazione è posizionata in una cartella condivisa e facilmente accessibile.
Per trovarla, apri **Esplora file** (l'icona a forma di cartella gialla in basso nello schermo) e naviga nel seguente percorso:

**Questo computer > Pubblica > SW_Vari**



---

## 2. Avviare l'applicazione
All'interno della cartella troverai un file chiamato ` local_proxy.exe` (potresti vederlo semplicemente come `local_proxy`).
Ti basterà fare **doppio clic** su questo file per avviare il proxy. 

*Nota: Non appena avvierai il programma, non vedrai apparire sul monitor finestre fastidiose o scritte strane; l'applicazione lavorerà per te in modo completamente invisibile e silenzioso.*


---

## 3. Verificare che l'applicazione sia in esecuzione (Il Pallino Verde)
Una volta avviato, il proxy configurerà automaticamente tutto ciò di cui hai bisogno. Per essere sicuro/a che sia attivo e in salute:
1. Guarda in basso a destra sul tuo schermo, nell'area vicino all'orologio e al controllo del volume.
2. Cerca la nuova icona con un **pallino verde**. 
   - *Suggerimento:* Se non la vedi subito, clicca sulla freccetta verso l'alto ( ^ ) per mostrare le icone nascoste.


Passando semplicemente il mouse sopra questa icona (senza premere nulla), apparirà la scritta: **"Proxy 127.0.0.1 porta 8888"**. Significa che il sistema è operativo!

---

## 4. Controllare lo stato e riavviare
Se dovessi notare un rallentamento o dei problemi temporanei di connessione, puoi "dare una scossa" al proxy riavviandolo con due semplici clic:

1. Fai **doppio clic** sull'icona col pallino verde in basso a destra.
2. Apparirà al centro dello schermo una piccola e semplice finestra di stato.
3. Clicca sul pulsante **"Riavvia Proxy"**.

Il proxy si riavvierà in un batter d'occhio.



## 5. Spegnere l'applicazione
Nella maggior parte dei casi non avrai mai bisogno di chiudere l'applicazione, e può rimanere sempre attiva. Tuttavia, se ti è stato richiesto di spegnerla completamente:
1. Fai **clic col tasto destro del mouse** sull'icona col pallino verde in basso a destra.
2. Dal piccolo menu che compare, clicca sulla voce **"Esci"**.

## Uso delle applicazioni

### Docker desktop

Per usare il proxy con Docker desktop, devi impostare il proxy nelle impostazioni di Docker desktop. Vai su **Settings > Resources > Proxies** e imposta il proxy su: `http://localhost:8888`

### Git

Per usare il proxy con Git, devi impostare il proxy nelle impostazioni di Git. Apri un terminale e digita i seguenti comandi:

```bash
git config --global http.proxy http://localhost:8888
git config --global https.proxy http://localhost:8888
```

### NPM

Per usare il proxy con NPM, devi impostare il proxy nelle impostazioni di NPM. Apri un terminale e digita i seguenti comandi:

```bash
npm config set proxy http://localhost:8888
npm config set https-proxy http://localhost:8888
```

potrebbe già funzionare visto che il proxy imposta le variabili d'ambiente HTTP_PROXY e HTTPS_PROXY, ma non è garantito.

### pip

Per usare il proxy con pip, devi impostare il proxy nelle impostazioni di pip. Apri un terminale e digita i seguenti comandi:

```bash
pip config set global.proxy http://localhost:8888
```

potrebbe già funzionare visto che il proxy imposta le variabili d'ambiente HTTP_PROXY e HTTPS_PROXY, ma non è garantito.

### Arduino IDE

Per usare il proxy con Arduino IDE, devi impostare il proxy nelle impostazioni di Arduino IDE. Vai su **File > Preferences** e imposta il proxy su: `http://localhost:8888`