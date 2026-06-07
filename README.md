# HNL Liga

Aplikacija omogućuje praćenje rezultata utakmica Prve HNL (Hrvatska nogometna liga). Timovi su unaprijed definirani u sustavu, a korisnicima je omogućeno dodavanje i brisanje utakmica, izmjena rezultata te praćenje ljestvice sortirane po bodovima.

## Funkcionalnosti

1. **dodaj_utakmicu** - Dodavanje nove utakmice odabirom domaćina i gosta, unosom golova i kola putem web sučelja.
2. **obrisi_utakmicu** - Brisanje utakmice iz evidencije.
3. **izmjeni_rezultat** - Izmjena golova odigrane utakmice, bodovi se automatski preračunavaju.
4. **filtriraj_po_kolu** - Filtriranje prikaza utakmica prema odabranom kolu.
5. **prikaz_ljestvice** - Prikaz ljestvice svih timova sortirane po bodovima, uz pobjede, remije, poraze i gol-razliku.
6. **vizualizacija_golova** - Grafički prikaz danih i primljenih golova po timu pomoću Chart.js-a.

## Pokretanje aplikacije

Za pokretanje aplikacije potrebno je imati instaliran Docker na računalu. Nakon toga preuzeti sve datoteke s GitHub repozitorija i spremiti ih u odabranu mapu na računalu.

Otvoriti CMD ili terminal na računalu i navigirati do mape sa spremljenim datotekama:

```
cd putanja/do/mape/hnl_projekt
```

Zatim izgraditi Docker image sljedećom naredbom:

```
docker build -t hnl-liga .
```

Nakon što je image izgrađen, pokrenuti kontejner sljedećom naredbom:

```
docker run -p 8080:8080 hnl-liga
```

Nakon što je kontejner pokrenut, otvoriti web preglednik i unijeti sljedeću adresu:

```
http://localhost:8080
```

Sada je moguće koristiti aplikaciju i pristupiti svim njezinim funkcionalnostima putem web preglednika. Baza podataka kreira se automatski pri prvom pokretanju, a 10 HNL timova automatski se unose u sustav.

## Autori

- **0303128156** – Unos i brisanje utakmica; filtriranje utakmica po kolu
- **0303126835** – Izmjena rezultata utakmica; prikaz ljestvice sortiran po bodovima; vizualizacija golova
