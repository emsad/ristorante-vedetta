# Ristorante Vedetta — prima bozza privata

Homepage statica di sette sezioni. La pubblicazione Sites resta privata e la
pagina include `noindex, nofollow` finché i contenuti non vengono verificati.

La fotografia della hero è il placeholder fornito dal cliente. Le copertine e
i PDF dei menu vengono dai file forniti. `scripts/build_menu_data.py` genera
`dist/menus.json` e `menu-sheet-template.csv`: quest'ultimo è pronto da importare
in Google Sheets, ma il sito non è ancora collegato a un foglio live.

I dati da confermare prima della pubblicazione al pubblico sono: fotografia
definitiva dell'esterno, storia completa e foto d'archivio, menu invernale,
carta dei liquori, recensioni con fonte, servizi/eventi effettivi, prezzi,
orari, numero WhatsApp e testi legali del footer.

Il numero di telefono e l'indirizzo sono stati verificati su elenchi pubblici;
vanno comunque confermati dal ristorante. Il pulsante WhatsApp resta disattivo
finché non viene fornito il numero corretto.

## Pagine interne

Oltre alla homepage (`dist/index.html`) ci sono: `/storia/`, `/menu/`, `/eventi/`,
`/contatti/`, `/privacy/`, `/cookie/` e `404.html`.

Il contenuto di ogni pagina sta in `src/pages/<pagina>.html`; header e footer sono
in `scripts/build_pages.py`. Dopo una modifica rigenera le pagine con:

    python3 scripts/build_pages.py

I punti da completare con il ristorante sono segnati nel codice con
`<!-- DA COMPLETARE -->` o `<!-- DA CONFERMARE -->` (storia, tappe, orari) e
nelle pagine legali (ragione sociale e P. IVA). Il modulo eventi non ha un
backend: prepara un'email a ristorantevedetta@gmail.com dal programma di posta.
