# CampusTask

CampusTask merupakan aplikasi CLI yang dirancang untuk membantu mahasiswa mengelola tugas perkuliahan secara individu. Melalui aplikasi ini, pengguna dapat mencatat tugas, menentukan prioritas dan deadline, memantau status pengerjaan, mencari tugas, serta melihat ringkasan deadline.

### Tujuan Aplikasi

- Membantu mahasiswa mencatat dan mengorganisasi tugas dari berbagai mata kuliah.
- Membantu mahasiswa menentukan prioritas tugas.
- Memudahkan pemantauan status pengerjaan tugas.
- Membantu mahasiswa mengetahui tugas yang terlambat, jatuh tempo hari ini, dan akan segera jatuh tempo.

## Team Members

| Nama | NRP |
|---|---|
| Marvel Timothy Noya | 5025251209 |
| Joel Angga Fransmartua Manalu | 5025251212 |

## Requirements

- Python **3.10 atau lebih baru**.
- Terminal atau command prompt.
- Tidak memerlukan instalasi package eksternal. Aplikasi menggunakan modul bawaan Python.

## How to Run

1. Pastikan Python 3.10 atau versi lebih baru telah terpasang.
2. Buka terminal atau command prompt.
3. Masuk ke direktori utama repository CampusTask, yaitu direktori yang berisi folder `src/`.
4. Jalankan aplikasi dengan perintah berikut:

   **Windows:**

   ```powershell
   py src/campustask.py
   ```

   **Linux / macOS:**

   ```bash
   python3 src/campustask.py
   ```

   Jika perintah `python` pada sistem mengarah ke Python 3.10 atau lebih baru, aplikasi juga dapat dijalankan menggunakan:

   ```bash
   python src/campustask.py
   ```

## Example Usage

Contoh berikut menunjukkan cara menambahkan tugas baru melalui menu aplikasi:

```text
========================================
               CAMPUS TASK
       Student Assignment Manager
========================================

  [1] Add New Task
  [2] View All Tasks
  [3] Update Task
  [4] Delete Task
  [5] Search & Filter Tasks
  [6] Deadline Overview

  [0] Exit

----------------------------------------
Select Menu: 1

========== ADD NEW TASK ==========
Task Title    : Implement Binary Search
Course        : Data Structures
Description   : Implementasi algoritma Binary Search
Deadline (YYYY-MM-DD): 2026-12-10
Priority (Low/Medium/High): High

Task successfully added!
Task ID : 1
Status  : To Do
```

Untuk melihat tugas yang telah ditambahkan, pilih menu `2` (**View All Tasks**). Gunakan ID tugas yang ditampilkan ketika ingin memperbarui atau menghapus tugas.