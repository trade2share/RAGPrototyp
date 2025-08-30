# 🚀 RAG System Cloud Deployment Guide

## 📋 Übersicht
Dieser Guide erklärt, wie du dein RAG-System in verschiedenen Cloud-Umgebungen deployen kannst.

## 🎯 Empfohlene Deployment-Strategien

### 1. Streamlit Cloud (Einfachster Weg)

#### Voraussetzungen:
- GitHub Repository mit deinem Code
- Streamlit Cloud Account (kostenlos)

#### Schritte:
1. **Code zu GitHub pushen:**
```bash
git add .
git commit -m "Initial commit for RAG system"
git push origin main
```

2. **Streamlit Cloud Setup:**
   - Gehe zu [share.streamlit.io](https://share.streamlit.io)
   - Verbinde dein GitHub Repository
   - Setze Umgebungsvariablen:
     - `OPENAI_API_KEY`
     - `PINECONE_API_KEY`
     - `INDEX_NAME`
   - Deploy!

#### Vorteile:
- ✅ Einfachster Deployment-Prozess
- ✅ Automatische Updates
- ✅ Kostenlos für kleine Projekte

---

### 2. Railway Deployment

#### Voraussetzungen:
- Railway Account
- GitHub Repository

#### Schritte:
1. **Railway Dashboard öffnen**
2. **"New Project" → "Deploy from GitHub repo"**
3. **Repository auswählen**
4. **Umgebungsvariablen setzen**
5. **Deploy starten**

#### Umgebungsvariablen in Railway:
```bash
OPENAI_API_KEY=your_openai_key
PINECONE_API_KEY=your_pinecone_key
INDEX_NAME=your_index_name
```

---

### 3. Render Deployment

#### Voraussetzungen:
- Render Account
- GitHub Repository

#### Schritte:
1. **Render Dashboard öffnen**
2. **"New +" → "Web Service"**
3. **GitHub Repository verbinden**
4. **Build Command:** `pip install -r requirements.txt`
5. **Start Command:** `streamlit run streamlit_app.py --server.port=$PORT --server.address=0.0.0.0`
6. **Umgebungsvariablen setzen**

---

### 4. Docker + Cloud Run (Google Cloud)

#### Voraussetzungen:
- Google Cloud Account
- Docker installiert
- gcloud CLI

#### Schritte:
1. **Lokalen Docker-Build testen:**
```bash
docker build -t rag-system .
docker run -p 8501:8501 rag-system
```

2. **Google Cloud konfigurieren:**
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

3. **Container zu Google Container Registry pushen:**
```bash
docker tag rag-system gcr.io/YOUR_PROJECT_ID/rag-system
docker push gcr.io/YOUR_PROJECT_ID/rag-system
```

4. **Cloud Run Service erstellen:**
```bash
gcloud run deploy rag-system \
  --image gcr.io/YOUR_PROJECT_ID/rag-system \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --set-env-vars="OPENAI_API_KEY=your_key,PINECONE_API_KEY=your_key,INDEX_NAME=your_index"
```

---

## 🔧 Lokales Testen

### Docker Compose (Empfohlen):
```bash
# Umgebungsvariablen setzen
export OPENAI_API_KEY="your_key"
export PINECONE_API_KEY="your_key"
export INDEX_NAME="your_index"

# App starten
docker-compose up --build
```

### Direkt mit Python:
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## 🌍 Umgebungsvariablen

### Erforderliche Variablen:
```bash
OPENAI_API_KEY=sk-...          # OpenAI API Key
PINECONE_API_KEY=...           # Pinecone API Key
INDEX_NAME=your-index-name     # Pinecone Index Name
```

### Optionale Variablen:
```bash
OPENAI_API_TYPE=open_ai        # API Type (Standard: open_ai)
PINECONE_ENVIRONMENT=us-west1-gcp  # Pinecone Environment
```

---

## 📊 Monitoring & Logs

### Streamlit Cloud:
- Automatische Logs im Dashboard
- Performance-Metriken verfügbar

### Railway/Render:
- Logs im Service-Dashboard
- Health Checks konfiguriert

### Google Cloud Run:
```bash
# Logs anzeigen
gcloud logs read --service=rag-system --limit=50

# Service-Status prüfen
gcloud run services describe rag-system --region=europe-west1
```

---

## 🚨 Troubleshooting

### Häufige Probleme:

1. **Umgebungsvariablen fehlen:**
   - Überprüfe alle erforderlichen Variablen
   - Verwende keine Anführungszeichen in den Werten

2. **Port-Konflikte:**
   - Stelle sicher, dass Port 8501 verfügbar ist
   - Verwende `$PORT` für Cloud-Plattformen

3. **Dependencies-Fehler:**
   - Überprüfe `requirements.txt`
   - Teste lokal vor dem Deployment

4. **API-Limits:**
   - Überprüfe OpenAI und Pinecone Quotas
   - Implementiere Rate Limiting bei Bedarf

---

## 💰 Kostenabschätzung

### Streamlit Cloud:
- **Free Tier**: Kostenlos (1 App, begrenzte Ressourcen)
- **Pro**: $10/Monat (mehr Apps, bessere Performance)

### Railway:
- **Free Tier**: $5 Credits/Monat
- **Pay-as-you-use**: Ab $5/Monat

### Render:
- **Free Tier**: Kostenlos (langsamere Startzeiten)
- **Paid**: Ab $7/Monat

### Google Cloud Run:
- **Pay-per-use**: ~$0.50-2/Monat für typische Nutzung
- **Free Tier**: 2 Millionen Requests/Monat

---

## 🎉 Nächste Schritte

1. **Wähle deine Deployment-Strategie**
2. **Teste lokal mit Docker**
3. **Deploye zu deiner gewählten Plattform**
4. **Überwache Performance und Logs**
5. **Skaliere bei Bedarf**

---

## 📞 Support

Bei Problemen:
1. Überprüfe die Logs deiner Cloud-Plattform
2. Teste lokal mit Docker
3. Überprüfe alle Umgebungsvariablen
4. Konsultiere die Plattform-spezifische Dokumentation
