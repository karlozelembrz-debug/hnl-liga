# ── Bazna slika: Python 3.11 slim ────────────────────────────
FROM python:3.11-slim

# ── Postavljanje radnog direktorija unutar kontejnera ─────────
WORKDIR /app

# ── Kopiranje dependency datoteke i instalacija paketa ────────
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Kopiranje cijelog projekta u kontejner ────────────────────
COPY . .

# ── Izlaganje porta 8080 (isti kao u app.py) ──────────────────
EXPOSE 8080

# ── Pokretanje Flask aplikacije ───────────────────────────────
CMD ["python", "backend/app.py"]
