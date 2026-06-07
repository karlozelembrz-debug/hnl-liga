# ⚽ HNL Liga – Web servis za praćenje rezultata

## Opis projekta

Web servis za praćenje rezultata utakmica Prve HNL (Hrvatska nogometna liga).  
Aplikacija omogućuje unos i pregled utakmica te praćenje ljestvice sortirane po bodovima.

Timovi su unaprijed definirani u sustavu (10 klubova Prve HNL), a korisniku je omogućeno upravljanje utakmicama i praćenje ljestvice. Aplikacija je namijenjena sportskim organizacijama, novinarima i navijačima koji žele jednostavan alat za praćenje natjecanja.

---

## Funkcionalnosti

- **Unos utakmice** – dodavanje utakmice odabirom domaćina i gosta iz dropdowna, unosom golova, kola i ID-a; bodovi se automatski računaju
- **Brisanje utakmice** – uklanjanje utakmice iz evidencije
- **Izmjena rezultata utakmice** – ažuriranje golova (bodovi se automatski preračunavaju)
- **Filtriranje utakmica po kolu** – prikaz utakmica određenog kola
- **Ljestvica** – prikaz svih timova sortirano po bodovima (uz pobjede, remije, poraze, gol-razliku)
- **Vizualizacija** – Chart.js graf golova danih i primljenih po timu

---

## Tehnologije

| Komponenta | Tehnologija |
|---|---|
| Backend | Python 3.11, Flask |
| ORM / baza | PonyORM, SQLite |
| Frontend | HTML, CSS, Bootstrap 5 |
| Templating | Jinja2 |
| Vizualizacija | Chart.js (CDN) |
| Kontejnerizacija | Docker |

---

## Struktura projekta

```
hnl_projekt/
├── backend/
│   └── app.py              # Flask aplikacija, PonyORM modeli, svi API endpointi
├── frontend/
│   ├── templates/
│   │   ├── base.html       # Zajednički layout s navbarom
│   │   ├── index.html      # Početna stranica
│   │   ├── utakmice.html   # CRUD za utakmice + izmjena rezultata
│   │   └── ljestvica.html  # Ljestvica sortirana po bodovima + vizualizacija
│   └── static/
│       └── css/
│           └── style.css   # Stilovi
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Pokretanje aplikacije lokalno (bez Dockera)

```bash
# 1. Instalacija ovisnosti
pip install -r requirements.txt

# 2. Pokretanje
python backend/app.py
```

Aplikacija je dostupna na: **http://localhost:8080**

---

## Pokretanje s Dockerom

```bash
# 1. Izgradnja Docker slike
docker build -t hnl-liga .

# 2. Pokretanje kontejnera
docker run -p 8080:8080 hnl-liga
```

Aplikacija je dostupna na: **http://localhost:8080**

> Baza podataka (`hnl.sqlite`) se kreira automatski pri prvom pokretanju. 10 HNL timova se automatski unose u bazu.

---

## API endpointi

### Timovi

| Metoda | Endpoint | Opis |
|---|---|---|
| GET | `/timovi` | Dohvati sve timove |

### Utakmice

| Metoda | Endpoint | Opis |
|---|---|---|
| GET | `/utakmice` | Dohvati sve utakmice |
| GET | `/utakmice?kolo=<n>` | Dohvati utakmice po kolu |
| POST | `/utakmice` | Dodaj novu utakmicu |
| PATCH | `/utakmice/<id>/rezultat` | Izmjeni rezultat utakmice |
| DELETE | `/utakmice/<id>` | Obriši utakmicu |

**POST /utakmice – primjer tijela zahtjeva:**
```json
{
  "id": 1,
  "tim_domacin_id": 1,
  "tim_gost_id": 2,
  "golovi_dom": 2,
  "golovi_gost": 1,
  "kolo": 1
}
```

**PATCH /utakmice/<id>/rezultat – primjer:**
```json
{
  "golovi_dom": 3,
  "golovi_gost": 0
}
```

### Ljestvica

| Metoda | Endpoint | Opis |
|---|---|---|
| GET | `/ljestvica` | Dohvati ljestvicu sortiranu po bodovima |

---

## Autori

- **0303128156** – Unos i brisanje utakmica; filtriranje utakmica po kolu
- **0303126835** – Izmjena rezultata utakmica; prikaz ljestvice sortiran po bodovima; vizualizacija golova
