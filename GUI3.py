import tkinter as tk
from tkinter import messagebox, ttk


def hitung_nilai():
    nama = entry_nama.get().strip()

    try:
        nilai_tugas = float(entry_tugas.get())
        nilai_ujian = float(entry_ujian.get())
    except ValueError:
        messagebox.showerror(
            "Input Salah",
            "Nilai tugas dan nilai ujian harus diisi dengan angka."
        )
        return

    if nama == "":
        messagebox.showerror("Input Salah", "Nama harus diisi.")
        return

    if not (0 <= nilai_tugas <= 100 and 0 <= nilai_ujian <= 100):
        messagebox.showerror(
            "Input Salah",
            "Nilai harus berada di antara 0 sampai 100."
        )
        return

    # Menghitung nilai rata-rata
    nilai_akhir = (nilai_tugas + nilai_ujian) / 2

    # Menambahkan bonus jika kotak bonus dicentang
    if bonus_var.get() == 1:
        nilai_akhir += 5

    # Nilai akhir tidak boleh lebih dari 100
    nilai_akhir = min(nilai_akhir, 100)

    # Menentukan nilai huruf
    if nilai_akhir >= 80:
        nilai_huruf = "A"
    elif nilai_akhir >= 70:
        nilai_huruf = "B"
    elif nilai_akhir >= 60:
        nilai_huruf = "C"
    else:
        nilai_huruf = "D"

    # Menentukan status berdasarkan kehadiran
    if kehadiran_var.get() == "Kurang":
        status = "Tidak lulus: kehadiran kurang dari 75%"
    elif nilai_akhir >= 60:
        status = "Lulus"
    else:
        status = "Tidak lulus"

    hasil = (
        f"Kelompok 28 | Shift XX\n"
        f"Nama: {nama}\n"
        f"Kelas: {kelas_box.get()}\n"
        f"Kehadiran: {kehadiran_var.get()}\n"
        f"Nilai akhir: {nilai_akhir:.1f}\n"
        f"Nilai huruf: {nilai_huruf}\n"
        f"Status: {status}"
    )

    messagebox.showinfo("Hasil Perhitungan", hasil)


# Membuat jendela utama
root = tk.Tk()
root.title("Kalkulator Nilai - Kelompok 28")
root.geometry("360x500")
root.resizable(False, False)

# Watermark kelompok
tk.Label(
    root,
    text="KELOMPOK 28 | SHIFT XX",
    font=("Arial", 9, "bold"),
    fg="red"
).pack(pady=(8, 0))

# Judul aplikasi
tk.Label(
    root,
    text="Kalkulator Nilai Sederhana",
    font=("Arial", 15, "bold")
).pack(pady=12)

# Input nama
tk.Label(root, text="Nama mahasiswa:").pack()
entry_nama = tk.Entry(root, justify="center")
entry_nama.pack(pady=(0, 8))

# Pilihan kelas menggunakan Combobox
tk.Label(root, text="Pilih kelas:").pack()
kelas_box = ttk.Combobox(
    root,
    values=["Pemrograman Dasar", "Matematika Diskrit", "Basis Data"],
    state="readonly"
)
kelas_box.current(0)
kelas_box.pack(pady=(0, 8))

# Input nilai tugas
tk.Label(root, text="Nilai tugas (0-100):").pack()
entry_tugas = tk.Entry(root, justify="center")
entry_tugas.pack(pady=(0, 8))

# Input nilai ujian
tk.Label(root, text="Nilai ujian (0-100):").pack()
entry_ujian = tk.Entry(root, justify="center")
entry_ujian.pack(pady=(0, 8))

# Pilihan kehadiran menggunakan Radiobutton
tk.Label(root, text="Kehadiran:").pack()
kehadiran_var = tk.StringVar(value="Cukup")

tk.Radiobutton(
    root,
    text="75% ke atas",
    variable=kehadiran_var,
    value="Cukup"
).pack()

tk.Radiobutton(
    root,
    text="Di bawah 75%",
    variable=kehadiran_var,
    value="Kurang"
).pack()

# Pilihan bonus menggunakan Checkbutton
bonus_var = tk.IntVar()
tk.Checkbutton(
    root,
    text="Bonus keaktifan (+5)",
    variable=bonus_var
).pack(pady=8)

# Tombol untuk menghitung
tk.Button(
    root,
    text="Hitung Nilai",
    command=hitung_nilai,
    bg="lightblue",
    width=20
).pack(pady=12)

# Menjalankan aplikasi
root.mainloop()