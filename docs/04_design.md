
# Design: CampusTask

## Menu Structure

### Main Menu

Berikut merupakan rancangan menu utama yang akan ditampilkan ketika aplikasi dijalankan.

| Menu | Fitur | Deskripsi |
|---|---|---|
| 1 | Add New Task | Menambahkan tugas perkuliahan baru. |
| 2 | View All Tasks | Menampilkan seluruh tugas yang tersimpan. |
| 3 | Update Task | Memperbarui informasi atau status tugas. |
| 4 | Delete Task | Menghapus tugas berdasarkan ID. |
| 5 | Search & Filter Tasks | Mencari dan menyaring tugas berdasarkan kriteria tertentu. |
| 6 | Deadline Overview | Menampilkan ringkasan tugas berdasarkan kondisi deadline. |
| 0 | Exit | Menutup aplikasi. |

Contoh tampilan menu utama:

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
  Select Menu:
```

### Add Task Menu

Ketika pengguna memilih Add New Task, sistem akan meminta informasi berikut:

| Input | Tipe Data | Keterangan |
|---|---|---|
| Title | String | Judul tugas, wajib diisi. |
| Course | String | Nama mata kuliah, wajib diisi. |
| Description | String | Deskripsi tambahan, opsional. |
| Deadline | Date | Tanggal pengumpulan dengan format YYYY-MM-DD. |
| Priority | String | Tingkat prioritas: Low, Medium, atau High. |

Status tugas akan ditetapkan secara otomatis menjadi To Do ketika tugas berhasil ditambahkan.

Contoh interaksi:

```text
========== ADD NEW TASK ==========

Task Title    : Implement Binary Search
Course        : Data Structures
Description   : Implementasi algoritma Binary Search
Deadline      : 2026-12-10
Priority      : High

Task successfully added!

Task ID : 1
Status  : To Do
==================================
```

### Update Task Menu

Pengguna dapat memperbarui informasi tugas berdasarkan ID.

Informasi yang dapat diperbarui meliputi:

1. Title
2. Course
3. Description
4. Deadline
5. Priority
6. Status

Contoh interaksi:

```text
========== UPDATE TASK ==========

Enter Task ID : 1

Selected Task:
Title    : Implement Binary Search
Course   : Data Structures
Deadline : 2026-12-10
Priority : High
Status   : To Do

Select information to update:
[1] Title
[2] Course
[3] Description
[4] Deadline
[5] Priority
[6] Status
[0] Cancel

Select Menu:
```

### Search & Filter Menu

Pengguna dapat mencari dan menyaring tugas menggunakan beberapa kriteria berikut:

| Kriteria | Pilihan |
|---|---|
| Search | Kata kunci pada judul atau mata kuliah. |
| Filter by Status | To Do, In Progress, Completed. |
| Filter by Priority | Low, Medium, High. |

Pengguna dapat menggabungkan beberapa kriteria pencarian dan penyaringan. Apabila beberapa kriteria digunakan sekaligus, sistem hanya menampilkan tugas yang memenuhi seluruh kriteria tersebut.

### Deadline Overview

Sistem akan menampilkan tugas dalam tiga kategori berdasarkan deadline:

| Kategori | Kondisi |
|---|---|
| Overdue | Deadline sebelum tanggal hari ini. |
| Due Today | Deadline sama dengan tanggal hari ini. |
| Upcoming | Deadline antara satu hingga tujuh hari setelah tanggal hari ini. |

Tugas dengan status Completed tidak akan dimasukkan ke dalam ketiga kategori tersebut.

## Data Storage

### Storage Method

CampusTask menggunakan file JSON sebagai media penyimpanan data secara lokal.

Seluruh informasi tugas disimpan dalam satu file bernama `tasks.json` yang berada di direktori utama proyek.

JSON dipilih karena memiliki struktur data yang sederhana, mudah dibaca, dan mendukung penyimpanan data dalam bentuk kumpulan objek.

### Task Data Structure

Setiap tugas memiliki atribut sebagai berikut:

| Attribute | Data Type | Description |
|---|---|---|
| id | Integer | ID unik yang dibuat secara otomatis. |
| title | String | Judul tugas. |
| course | String | Nama mata kuliah. |
| description | String | Deskripsi tambahan tugas, dapat berupa string kosong. |
| deadline | String | Tanggal pengumpulan dengan format YYYY-MM-DD. |
| priority | String | Tingkat prioritas: Low, Medium, atau High. |
| status | String | Status pengerjaan tugas. |

### JSON Data Format

Berikut merupakan contoh struktur data yang digunakan dalam `tasks.json`:

```json
{
  "next_id": 2,
  "tasks": [
    {
      "id": 1,
      "title": "Implement Binary Search",
      "course": "Data Structures",
      "description": "Implementasi algoritma Binary Search",
      "deadline": "2026-12-10",
      "priority": "High",
      "status": "To Do"
    }
  ]
}
```

Atribut `next_id` digunakan untuk menentukan ID berikutnya ketika pengguna menambahkan tugas baru.

Setiap kali tugas berhasil ditambahkan, nilai `next_id` akan bertambah satu. Dengan demikian, ID yang telah digunakan sebelumnya tidak akan digunakan kembali meskipun tugas terkait telah dihapus.

### Data Persistence

Proses penyimpanan dan pemuatan data dilakukan melalui mekanisme berikut:

1. Ketika aplikasi dijalankan, sistem memeriksa keberadaan file `tasks.json`.
2. Jika file tersedia, sistem memuat seluruh data tugas ke dalam program.
3. Jika file belum tersedia, sistem memulai dengan daftar tugas kosong dan membuat struktur penyimpanan awal.
4. Setiap penambahan, perubahan, atau penghapusan tugas akan disimpan ke dalam `tasks.json`.
5. Ketika aplikasi dijalankan kembali, seluruh data yang sebelumnya tersimpan akan dimuat kembali.

## Code Structure

Program akan disusun menggunakan beberapa fungsi agar setiap fitur memiliki tanggung jawab yang jelas dan mudah dikelola.

Berikut merupakan rancangan fungsi beserta hubungan dengan requirements:

| Function | Responsibility | Requirement |
|---|---|---|
| `main()` | Menjalankan alur utama aplikasi dan menu navigasi. | NFR1, NFR2 |
| `display_menu()` | Menampilkan pilihan menu utama. | NFR1 |
| `load_tasks()` | Memuat data tugas dari file JSON. | R12, NFR3 |
| `save_tasks()` | Menyimpan perubahan data tugas ke file JSON. | R11, NFR3 |
| `generate_task_id()` | Menghasilkan ID unik untuk tugas baru. | R3 |
| `add_task()` | Menambahkan tugas baru. | R1, R2, R3 |
| `view_tasks()` | Menampilkan seluruh tugas yang tersimpan. | R4 |
| `update_task()` | Memperbarui informasi atau status tugas. | R2, R5, R13 |
| `delete_task()` | Menghapus tugas berdasarkan ID. | R6, R13 |
| `search_tasks()` | Mencari tugas berdasarkan judul atau mata kuliah. | R7 |
| `filter_tasks()` | Menyaring tugas berdasarkan status dan prioritas. | R8 |
| `show_deadline_overview()` | Menampilkan ringkasan tugas berdasarkan deadline. | R9 |
| `classify_deadline()` | Mengelompokkan tugas ke kategori Overdue, Due Today, dan Upcoming. | R10 |
| `validate_task_data()` | Memvalidasi informasi tugas sebelum disimpan atau diperbarui. | R2, NFR2 |
| `find_task_by_id()` | Mencari tugas berdasarkan ID yang diberikan pengguna. | R13 |