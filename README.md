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

## Model di Hugging Face (untuk hosting)

1. Buat token di https://huggingface.co/settings/tokens (izin **Write**).
2. Di komputer: `pip install huggingface_hub`, lalu `huggingface-cli login`.
3. Jalankan `python upload_model.py NAMA_PENGGUNA/indobert-klasifikasi-buku`.
4. Di hosting (mis. Streamlit Cloud), isi **Secrets**:

```
MODEL_REPO = "NAMA_PENGGUNA/indobert-klasifikasi-buku"
HF_TOKEN = "hf_xxx"
```

Aplikasi memakai folder `model_indobert` lokal bila ada, dan jatuh ke `MODEL_REPO` bila tidak.

## Fitur

- Klasifikasi Teks (satu kalimat)
- Klasifikasi Massal (PDF atau CSV)
- Evaluasi Model (unggah `data_uji.csv`)
