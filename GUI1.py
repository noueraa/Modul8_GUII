import tkinter as tk 

from tkinter import messagebox, ttk 

 

MATA_KULIAH = { 

    "Pemrograman Dasar": 3, 

    "Matematika Diskrit": 3, 

    "Praktikum Pemrograman": 1, 

} 

BOBOT = {"tugas": 0.3, "uts": 0.3, "uas": 0.4} 

BONUS_AKTIF = 2 

BONUS_EXTRA = 3 

 

 

class AplikasiNilai: 

    def __init__(self, root): 

        root.title("Kalkulator Nilai Kelompok XX") 

        root.geometry("360x560") 

        root.resizable(False, False) 

 

        # Label 

        tk.Label(root, text="Kalkulator Nilai Mahasiswa", font=("Arial", 14, "bold")).pack(pady=10) 

 

        # Label + Entry 

        self.entry_nama = self.buat_input(root, "Nama:") 

        self.entry_nim = self.buat_input(root, "NIM:") 

        self.entry_tugas = self.buat_input(root, "Nilai Tugas (0-100):") 

        self.entry_uts = self.buat_input(root, "Nilai UTS (0-100):") 

        self.entry_uas = self.buat_input(root, "Nilai UAS (0-100):") 

 

        # Combobox 

        tk.Label(root, text="Mata Kuliah:").pack(pady=(10, 0)) 

        self.combo_mk = ttk.Combobox(root, values=list(MATA_KULIAH), state="readonly") 

        self.combo_mk.current(0) 

        self.combo_mk.pack(pady=3) 

 

        # Radiobutton 

        tk.Label(root, text="Kehadiran:").pack(pady=(10, 0)) 

        self.var_hadir = tk.StringVar(value="Cukup") 

        frame = tk.Frame(root) 

        frame.pack() 

        tk.Radiobutton(frame, text="75% ke atas", variable=self.var_hadir, value="Cukup").pack(side="left", padx=5) 

        tk.Radiobutton(frame, text="Di bawah 75%", variable=self.var_hadir, value="Kurang").pack(side="left", padx=5) 

 

        # Checkbutton 

        tk.Label(root, text="Bonus:").pack(pady=(10, 0)) 

        self.var_aktif = tk.IntVar() 

        self.var_extra = tk.IntVar() 

        tk.Checkbutton(root, text=f"Aktif di kelas (+{BONUS_AKTIF})", variable=self.var_aktif).pack() 

        tk.Checkbutton(root, text=f"Tugas tambahan (+{BONUS_EXTRA})", variable=self.var_extra).pack() 

 

        # Button 

        tk.Button(root, text="Hitung Nilai", command=self.hitung, 

                  bg="lightblue", width=20).pack(pady=20) 

 

    def buat_input(self, root, teks): 

        tk.Label(root, text=teks).pack() 

        entry = tk.Entry(root, width=25) 

        entry.pack(pady=2) 

        return entry 

 

    def ambil_nilai(self, entry, nama_field): 

        try: 

            nilai = float(entry.get().strip().replace(",", ".")) 

        except ValueError: 

            raise ValueError(f"Nilai {nama_field} harus berupa angka!") 

        if nilai < 0 or nilai > 100: 

            raise ValueError(f"Nilai {nama_field} harus 0 sampai 100!") 

        return nilai 

 

    def hitung(self): 

        nama = self.entry_nama.get().strip() 

        nim = self.entry_nim.get().strip() 

 

        # Validasi input 

        if nama == "" or nim == "": 

            messagebox.showerror("Error", "Nama dan NIM wajib diisi!") 

            return 

        if not nim.isdigit(): 

            messagebox.showerror("Error", "NIM harus berupa angka!") 

            return 

        try: 

            tugas = self.ambil_nilai(self.entry_tugas, "Tugas") 

            uts = self.ambil_nilai(self.entry_uts, "UTS") 

            uas = self.ambil_nilai(self.entry_uas, "UAS") 

        except ValueError as e: 

            messagebox.showerror("Error", str(e)) 

            return 

 

        # Hitung nilai akhir 

        akhir = tugas * BOBOT["tugas"] + uts * BOBOT["uts"] + uas * BOBOT["uas"] 

        if self.var_aktif.get() == 1: 

            akhir += BONUS_AKTIF 

        if self.var_extra.get() == 1: 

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

            f"Nama: {nama}\nNIM: {nim}\nMata Kuliah: {mk} ({MATA_KULIAH[mk]} SKS)\n\n" 

            f"Nilai Akhir: {akhir:.2f}\nNilai Huruf: {huruf}\nStatus: {status}" 

        ) 

if __name__ == "__main__": 

    root = tk.Tk() 

    app = AplikasiNilai(root) 
 

root.mainloop() 

 

 