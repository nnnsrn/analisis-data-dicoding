# Beijing Air Quality Analysis Dashboard

Dashboard interaktif menggunakan Streamlit untuk memvisualisasikan tren polutan **PM2.5**, pengaruh faktor meteorologi, dan distribusi kategori kualitas udara di 12 stasiun pemantauan Beijing (2013–2017).

## Setup Environment - Shell/Terminal
```bash
mkdir proyek_analisis_data
cd proyek_analisis_data
pipenv install
pipenv shell
pip install -r requirements.txt
```

Atau jika menggunakan `pip` secara langsung:
```bash
pip install -r requirements.txt
```

## Run Streamlit App
Jalankan perintah berikut dari direktori utama (`submission/`):
```bash
streamlit run dashboard/dashboard.py
```