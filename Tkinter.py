import tkinter as tk
from tkinter import ttk

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")
root.resizable(False, False)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(0, weight=1)

# Label judul
judul_label = ttk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", font=("Arial", 14, "bold") , anchor="center")
judul_label.grid(row=0, column=0, columnspan=2, pady=20, sticky="n")

# Membuat 10 input nilai mata pelajaran
entries = []
for i in range(10):
    label = ttk.Label(root, text=f"Nilai Mata Pelajaran {i+1}:")
    label.grid(row=i+1, column=0, padx=10, pady=5, sticky="n")
    entry = ttk.Entry(root, width=20)
    entry.grid(row=i+1, column=1, padx=10, pady=5)
    entries.append(entry)

# Fungsi prediksi
def tampilkan_hasil():
    hasil_label.config(text="Prodi yang cocok: Teknologi Informasi", foreground="blue")

# Tombol hasil prediksi
tombol_prediksi = ttk.Button(root, text="Hasil Prediksi", command=tampilkan_hasil)
tombol_prediksi.grid(row=12, column=0, columnspan=2, pady=20)

# Label hasil keluaran
hasil_label = ttk.Label(root, text="", font=("Arial", 12, "italic"))
hasil_label.grid(row=13, column=0, columnspan=2, pady=10)

# Menjalankan GUI
root.mainloop()
