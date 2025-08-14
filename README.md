# EconViz AI

**EconViz AI** adalah aplikasi web berbasis Flask untuk mengunggah data ekonomi (CSV, PDF, atau TXT), menampilkan grafik tren (CPI, GDP Growth, dan Unemployment Rate), serta menganalisis data menggunakan AI (OpenAI & Gemini).

## Fitur
- **Upload CSV** untuk visualisasi data ekonomi.
- **Upload PDF/TXT/CSV** untuk dianalisis AI.
- **Integrasi OpenAI dan Google Gemini**.
- **Chart interaktif** (dengan Chart.js di front-end).
- **Contoh dataset bawaan** (`sample_economy.csv`).

## Struktur Proyek
```bash
❯ tree -L 2
.
├── Dockerfile
├── LAPORAN KEUANGAN.pdf
├── README.md
├── app.py
├── data
│   └── sample_economy.csv
├── docker-compose.yml
├── providers
│   ├── __init__.py
│   ├── gemini_provider.py
│   └── openai_provider.py
├── requirements.txt
├── sampledataset.csv
├── services
│   └── text_extraction.py
├── static
│   ├── css
│   └── js
├── templates
│   ├── analyze.html
│   ├── base.html
│   └── index.html
└── uploads
    └── sampletestdata.csv
```
## Persyaratan
- Python 3.11+
- API Key:
  - OpenAI (`OPENAI_API_KEY`)
  - Google Gemini (`GEMINI_API_KEY`)
- Paket yang diperlukan:
```python
Flask==3.0.3
python-dotenv==1.0.1
pandas==2.2.2
PyPDF2==3.0.1
google-generativeai==0.7.2
requests==2.32.3
```

## RUNNING 
```bash
docker compose up -d --build
```
### aplikasi berjalan di localhost
```
http://127.0.0.1:5000
```
## Hasil Akhir
### Halaman Utama (/)
#### Upload file CSV ekonomi dengan kolom:
    date (format YYYY-MM-DD)
    cpi
    gdp_growth
    unemployment_rate
![Dashboard Example](doc/img/capture-dashboard.png)
### Halaman Analisis (/analyze)
#### Upload PDF/TXT/CSV
![Analysis Example](doc/img/capture-analysis.png)
