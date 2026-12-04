# Dataset gare pubbliche aperte in Italia

**Serie storica giornaliera delle gare d'appalto pubbliche aperte in Italia**: quante sono, quante nuove ogni giorno,
quante in scadenza, il valore dichiarato, per regione, settore e categoria SOA. Si aggiorna da solo ogni mattina.

I numeri vengono dal [Bollettino gare di Appaltare](https://gare.appaltare.com/?utm_source=github&utm_medium=repo&utm_campaign=dataset),
che raccoglie ogni giorno le gare dai portali ufficiali (Pubblicità legale ANAC, TED, MEPA, piattaforme regionali, albi di comuni e ASL)
e toglie i doppioni.

## Oggi

<!-- OGGI -->
Aggiornato il 2026-12-04.

| | |
|---|---|
| Gare pubbliche aperte | **6.195** |
| Nuove nelle ultime 24 ore | 777 |
| Scadono entro 7 giorni | 2.503 |
| Valore dichiarato (gare con importo) | 12,5 mld € |
| Regione con più gare | Lombardia (1.143) |
<!-- /OGGI -->

## File

| File | Contenuto | Una riga per |
|---|---|---|
| [`serie/totali.csv`](serie/totali.csv) | gare aperte, nuove nelle ultime 24 ore, in scadenza entro 7 giorni, gare con importo, valore dichiarato | giorno |
| [`serie/regioni.csv`](serie/regioni.csv) | gare aperte e valore dichiarato | giorno × regione |
| [`serie/settori.csv`](serie/settori.csv) | gare aperte e valore dichiarato | giorno × settore |
| [`serie/categorie_soa.csv`](serie/categorie_soa.csv) | gare di lavori che indicano la categoria SOA | giorno × categoria |
| [`giornaliero/`](giornaliero/) | la fotografia completa di ogni giorno in JSON | giorno |

## Come sono calcolati

- **Gara aperta**: scadenza delle offerte tra adesso e due anni (le date oltre i due anni sono errori dei portali e restano fuori).
- **Valore dichiarato**: somma degli importi indicati dagli enti tra 1 € e 5 miliardi; molte gare non indicano l'importo.
- **Settore e categorie SOA**: letti dall'AI di Appaltare dal testo della gara; vanno verificati nel disciplinare.
- L'aggiornamento parte ogni mattina alle 7 (ora italiana) con l'azione di GitHub in [`.github/workflows/aggiorna.yml`](.github/workflows/aggiorna.yml).

## Usarli

```python
import pandas as pd
totali = pd.read_csv("https://raw.githubusercontent.com/appaltare/dataset-gare-pubbliche/main/serie/totali.csv", parse_dates=["giorno"])
```

API in tempo reale: [`https://gare.appaltare.com/api/numeri`](https://gare.appaltare.com/api/numeri) ·
per cercare le singole gare dagli assistenti AI: [server MCP gare pubbliche](https://github.com/appaltare/mcp-gare-pubbliche).

## Licenza

[CC BY 4.0](LICENSE): uso libero, anche commerciale, citando la fonte «Dati: Appaltare.com – github.com/appaltare/dataset-gare-pubbliche».

---

A cura di [Appaltare](https://appaltare.com/?utm_source=github&utm_medium=repo&utm_campaign=dataset), la piattaforma italiana per trovare le gare
pubbliche e preparare la documentazione con l'AI. Se il dataset ti è utile, lascia una ⭐.
