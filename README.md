# Klasifikasi Teks Pembelajaran Mendalam dengan IndoBERT

Aplikasi Streamlit untuk mengklasifikasikan kalimat buku Bahasa Indonesia ke dalam
tiga kategori pembelajaran mendalam: **Berkesadaran**, **Bermakna**, dan **Menyenangkan**.

Pascalifran Hendrawan (065121171), Ilmu Komputer, FMIPA, Universitas Pakuan Bogor.

## Menjalankan

```
pip install -r requirements.txt
streamlit run app.py
```

## Model

Berkas model hasil fine-tuning (`model_indobert/`) tidak disertakan di repositori karena
ukurannya melebihi batas GitHub. Latih model dengan notebook Google Colab, ekstrak
`model_indobert.zip`, lalu letakkan folder `model_indobert` bersebelahan dengan `app.py`.

## Fitur

- Klasifikasi Teks (satu kalimat)
- Klasifikasi Massal (PDF atau CSV)
- Evaluasi Model (unggah `data_uji.csv`)
