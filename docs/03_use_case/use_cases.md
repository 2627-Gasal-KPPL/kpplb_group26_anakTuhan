
# Use Cases: CampusTask

## Use Case Diagram

![Use Case Diagram](use_case_diagram.png)

## UC1: Add Task

- **Actor:** Mahasiswa
- **Requirements:** R1, R2, R3, R11
- **Description:** Memungkinkan mahasiswa menambahkan tugas perkuliahan baru ke dalam CampusTask.

### Main Flow
1. Mahasiswa memilih menu Add New Task.
2. Sistem meminta mahasiswa memasukkan judul tugas, mata kuliah, deskripsi, deadline, dan prioritas.
3. Mahasiswa mengisi informasi tugas.
4. Sistem memvalidasi seluruh input yang diberikan.
5. Sistem membuat ID unik secara otomatis dan menetapkan status awal tugas sebagai To Do.
6. Sistem menyimpan tugas baru.
7. Sistem menampilkan pesan bahwa tugas berhasil ditambahkan.

### Alternative Flow / Wrong Input
- Judul atau mata kuliah kosong: Sistem menampilkan pesan bahwa kolom wajib diisi.
- Deadline tidak valid: Sistem menampilkan pesan kesalahan format tanggal.
- Prioritas tidak sesuai: Sistem menampilkan pilihan prioritas yang valid, yaitu Low, Medium, dan High.
- Input tidak valid: Sistem meminta mahasiswa memasukkan kembali informasi yang benar tanpa menyimpan tugas.

---

## UC2: View Tasks

- **Actor:** Mahasiswa
- **Requirements:** R4, R12
- **Description:** Memungkinkan mahasiswa melihat seluruh tugas yang telah tersimpan di dalam CampusTask.

### Main Flow
1. Mahasiswa memilih menu View All Tasks.
2. Sistem mengambil data tugas yang telah dimuat dari penyimpanan lokal.
3. Sistem menampilkan daftar tugas beserta ID, judul, mata kuliah, deadline, prioritas, dan status pengerjaan.
4. Mahasiswa melihat informasi tugas yang ditampilkan.

### Alternative Flow / Wrong Input
- Belum ada tugas yang tersimpan: Sistem menampilkan pesan bahwa daftar tugas masih kosong.
- Data tidak dapat dimuat: Sistem menampilkan pesan kesalahan dan memberikan informasi bahwa data tugas tidak dapat diakses.

---

## UC3: Update Task

- **Actor:** Mahasiswa
- **Requirements:** R2, R5, R11, R13
- **Description:** Memungkinkan mahasiswa memperbarui informasi maupun status pengerjaan tugas yang telah tersimpan.

### Main Flow
1. Mahasiswa memilih menu Update Task.
2. Sistem meminta mahasiswa memasukkan ID tugas.
3. Mahasiswa memasukkan ID tugas yang ingin diperbarui.
4. Sistem mencari tugas berdasarkan ID yang diberikan.
5. Sistem menampilkan informasi tugas yang dipilih.
6. Mahasiswa memilih informasi yang ingin diperbarui, meliputi judul, mata kuliah, deskripsi, deadline, prioritas, atau status.
7. Mahasiswa memasukkan informasi terbaru.
8. Sistem memvalidasi perubahan yang diberikan.
9. Sistem memperbarui dan menyimpan informasi tugas.
10. Sistem menampilkan pesan bahwa tugas berhasil diperbarui.

### Alternative Flow / Wrong Input
- ID tugas tidak ditemukan: Sistem menampilkan pesan bahwa tugas tidak ditemukan.
- Input perubahan tidak valid: Sistem menampilkan pesan kesalahan dan meminta mahasiswa memasukkan informasi yang benar.
- Tidak ada perubahan yang dilakukan: Sistem kembali ke menu sebelumnya tanpa mengubah data tugas.

---

## UC4: Delete Task

- **Actor:** Mahasiswa
- **Requirements:** R6, R11, R13
- **Description:** Memungkinkan mahasiswa menghapus tugas yang telah tersimpan berdasarkan ID tugas.

### Main Flow
1. Mahasiswa memilih menu Delete Task.
2. Sistem meminta mahasiswa memasukkan ID tugas.
3. Mahasiswa memasukkan ID tugas yang ingin dihapus.
4. Sistem mencari tugas berdasarkan ID yang diberikan.
5. Sistem menampilkan informasi tugas dan meminta konfirmasi penghapusan.
6. Mahasiswa memberikan konfirmasi untuk menghapus tugas.
7. Sistem menghapus tugas dari daftar dan menyimpan perubahan data.
8. Sistem menampilkan pesan bahwa tugas berhasil dihapus.

### Alternative Flow / Wrong Input
- ID tugas tidak ditemukan: Sistem menampilkan pesan bahwa tugas tidak ditemukan.
- Mahasiswa membatalkan penghapusan: Sistem tidak menghapus tugas dan kembali ke menu sebelumnya.

---

## UC5: Search & Filter Tasks

- **Actor:** Mahasiswa
- **Requirements:** R7, R8
- **Description:** Memungkinkan mahasiswa mencari dan menyaring tugas berdasarkan kata kunci, status pengerjaan, maupun tingkat prioritas.

### Main Flow
1. Mahasiswa memilih menu Search & Filter Tasks.
2. Sistem menampilkan pilihan pencarian dan penyaringan.
3. Mahasiswa memilih kriteria yang ingin digunakan.
4. Mahasiswa memasukkan kata kunci jika menggunakan pencarian berdasarkan judul atau mata kuliah, atau memilih kriteria status dan prioritas.
5. Sistem memproses kriteria pencarian dan penyaringan.
6. Sistem menampilkan daftar tugas yang sesuai dengan kriteria yang diberikan.

### Alternative Flow / Wrong Input
- Tidak ditemukan tugas yang sesuai: Sistem menampilkan pesan bahwa tugas tidak ditemukan.
- Kriteria filter tidak valid: Sistem menampilkan pesan kesalahan dan meminta mahasiswa memilih kriteria yang tersedia.
- Daftar tugas masih kosong: Sistem menampilkan pesan bahwa belum ada tugas yang dapat dicari atau disaring.

---

## UC6: Deadline Overview

- **Actor:** Mahasiswa
- **Requirements:** R9, R10
- **Description:** Memungkinkan mahasiswa melihat ringkasan tugas berdasarkan kondisi deadline agar dapat memantau tugas yang terlambat, jatuh tempo hari ini, dan akan segera jatuh tempo.

### Main Flow
1. Mahasiswa memilih menu Deadline Overview.
2. Sistem mengambil seluruh data tugas yang tersimpan.
3. Sistem memeriksa deadline dan status setiap tugas.
4. Sistem mengelompokkan tugas yang belum Completed ke dalam tiga kategori:
   - **Overdue:** Tugas yang memiliki deadline sebelum tanggal hari ini.
   - **Due Today:** Tugas yang memiliki deadline pada tanggal hari ini.
   - **Upcoming:** Tugas yang memiliki deadline antara satu hingga tujuh hari setelah tanggal hari ini.
5. Sistem menampilkan ringkasan tugas berdasarkan kategori tersebut.

### Alternative Flow / Wrong Input
- Tidak ada tugas dalam suatu kategori: Sistem menampilkan pesan bahwa tidak ada tugas pada kategori tersebut.
- Tidak ada tugas yang tersimpan: Sistem menampilkan pesan bahwa belum ada tugas untuk ditampilkan.
- Tugas berstatus Completed: Sistem tidak memasukkan tugas tersebut ke dalam kategori Overdue, Due Today, maupun Upcoming.

---

## Use Case Summary

| Use Case ID | Use Case Name | Related Requirements |
|---|---|---|
| UC1 | Add Task | R1, R2, R3, R11 |
| UC2 | View Tasks | R4, R12 |
| UC3 | Update Task | R2, R5, R11, R13 |
| UC4 | Delete Task | R6, R11, R13 |
| UC5 | Search & Filter Tasks | R7, R8 |
| UC6 | Deadline Overview | R9, R10 |
