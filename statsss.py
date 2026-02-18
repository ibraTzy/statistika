import pandas as pd
import os


data_karyawan = {
    "No": [1, 2, 3, 4, 5],
    "Nama Karyawan": ["Ichika", "Nino", "Miku", "Yotsuba", "Itsuki"  ],
    "Departemen": ["IT", "IT", "HR", "Maketing", "Finance"],
    "Tingkat Jabatan": ["Junior", "Junior", "Manager", "Senior", "Manager"],
    "Skor Iq": ["110", "120", "115", "100", "105" ],
    "Gaji": ["8.000.000", "8.000.000", "15.000.000", "10.000.000", "15.000.000"]
    
}


df_karyawan = pd.DataFrame(data_karyawan)

print("--- Laporan Data Karyawan ---")
print(df_karyawan.to_string(index=False))
print("-" * 42)

file_excel = "Data Karyawan.xlsx"
df_karyawan.to_excel(file_excel, index=False)
df_karyawan.to_csv("Data Karyawan.csv", index=False)
print(f"File berhasil disimpan. Membuka {file_excel}...")

# Membuka file otomatis (Windows)
os.startfile(file_excel)     