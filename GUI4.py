import tkinter as tk
from tkinter import messagebox, ttk

MATA_KULIAH = {
    "Pemrograman Dasar": 3,
    "Matematika Diskrit": 3,
    "Praktikum Pemrograman": 1
}

BONUS_AKTIF = 2
BONUS_EXTRA = 3


class AplikasiNilai:
    def __init__(self, root):
        self.root = root
        root.title("Kalkulator Nilai Kelompok 28")
        root.geometry("360x560")
        root.resizable(False, False)

        tk.Label(
            root,
            text="Kalkulator Nilai Mahasiswa",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        self.entry_nama = self.buat_input(root, "Nama:")
        self.entry_nim = self.buat_input(root, "NIM:")
        self.entry_tugas = self.buat_input(root, "Nilai Tugas (0-100):")
        self.entry_uts = self.buat_input(root, "Nilai UTS (0-100):")
        self.entry_uas = self.buat_input(root, "Nilai UAS (0-100):")

        tk.Label(root, text="Mata Kuliah:").pack(pady=(10, 0))
        self.combo_mk = ttk.Combobox(
            root,
            values=list(MATA_KULIAH.keys()),
            state="readonly"
        )
        self.combo_mk.current(0)
        self.combo_mk.pack()

        tk.Label(root, text="Kehadiran:").pack(pady=(10, 0))
        self.var_hadir = tk.StringVar(value="Cukup")

        tk.Radiobutton(
            root,
            text="75% ke atas",
            variable=self.var_hadir,
            value="Cukup"
        ).pack()

        tk.Radiobutton(
            root,
            text="Di bawah 75%",
            variable=self.var_hadir,
            value="Kurang"
        ).pack()

        tk.Label(root, text="Bonus:").pack(pady=(10, 0))
        self.var_aktif = tk.IntVar()
        self.var_extra = tk.IntVar()

        tk.Checkbutton(
            root,
            text=f"Aktif di kelas (+{BONUS_AKTIF})",
            variable=self.var_aktif
        ).pack()

        tk.Checkbutton(
            root,
            text=f"Tugas tambahan (+{BONUS_EXTRA})",
            variable=self.var_extra
        ).pack()

        tk.Button(
            root,
            text="Hitung Nilai",
            command=self.hitung,
            bg="lightblue",
            width=20
        ).pack(pady=20)

    def buat_input(self, parent, label):
        tk.Label(parent, text=label).pack(pady=(5, 0))
        entry = tk.Entry(parent, justify="center")
        entry.pack()
        return entry

    def hitung(self):
        nama = self.entry_nama.get().strip()
        nim = self.entry_nim.get().strip()

        try:
            tugas = float(self.entry_tugas.get())
            uts = float(self.entry_uts.get())
            uas = float(self.entry_uas.get())
        except ValueError:
            messagebox.showerror(
                "Kesalahan",
                "Nilai tugas, UTS, dan UAS harus diisi dengan angka."
            )
            return

        if not nama or not nim:
            messagebox.showerror(
                "Kesalahan",
                "Nama dan NIM harus diisi."
            )
            return

        if any(nilai < 0 or nilai > 100 for nilai in (tugas, uts, uas)):
            messagebox.showerror(
                "Kesalahan",
                "Nilai harus berada di antara 0 sampai 100."
            )
            return

        # Nilai akhir: Tugas 30%, UTS 30%, dan UAS 40%.
        akhir = (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)

        if self.var_aktif.get():
            akhir += BONUS_AKTIF

        if self.var_extra.get():
            akhir += BONUS_EXTRA

        akhir = min(akhir, 100)

        if akhir >= 80:
            huruf = "A"
        elif akhir >= 70:
            huruf = "B"
        elif akhir >= 60:
            huruf = "C"
        elif akhir >= 50:
            huruf = "D"
        else:
            huruf = "E"

        if self.var_hadir.get() == "Kurang":
            status = "TIDAK LULUS (kehadiran di bawah 75%)"
        elif huruf in ("D", "E"):
            status = "TIDAK LULUS"
        else:
            status = "LULUS"

        mk = self.combo_mk.get()

        messagebox.showinfo(
            "Hasil Nilai",
            f"Nama: {nama}\n"
            f"NIM: {nim}\n"
            f"Mata Kuliah: {mk}\n"
            f"Nilai Akhir: {akhir:.2f}\n"
            f"Nilai Huruf: {huruf}\n"
            f"Status: {status}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiNilai(root)
    root.mainloop()