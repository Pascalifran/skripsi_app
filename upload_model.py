"""Unggah folder model_indobert ke Hugging Face Hub (dijalankan sekali di komputer sendiri).

Persiapan:
    pip install huggingface_hub
    huggingface-cli login          # tempel token dengan izin Write

Pemakaian:
    python upload_model.py NAMA_PENGGUNA/indobert-klasifikasi-buku
"""
import sys
from huggingface_hub import HfApi

if len(sys.argv) != 2 or "/" not in sys.argv[1]:
    sys.exit("Pemakaian: python upload_model.py NAMA_PENGGUNA/NAMA_MODEL")

repo_id = sys.argv[1]
api = HfApi()
api.create_repo(repo_id, repo_type="model", private=True, exist_ok=True)
api.upload_folder(folder_path="model_indobert", repo_id=repo_id, repo_type="model")
print(f"Selesai: https://huggingface.co/{repo_id}")
