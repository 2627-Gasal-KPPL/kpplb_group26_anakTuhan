
# Requirements: CampusTask

## Functional Requirements

Functional Requirements menjelaskan fungsi-fungsi yang harus disediakan oleh CampusTask untuk memenuhi kebutuhan pengguna.

| ID | Requirement | Deskripsi |
|---|---|---|
| R1 | Add Task | Sistem harus memungkinkan pengguna menambahkan tugas baru dengan mengisi judul, mata kuliah, deadline, dan prioritas. Pengguna juga dapat menambahkan deskripsi sebagai informasi tambahan. |
| R2 | Input Validation | Sistem harus memvalidasi input tugas. Judul, mata kuliah, deadline, dan prioritas wajib diisi. Deadline harus menggunakan format tanggal yang valid, sedangkan prioritas harus berupa Low, Medium, atau High. |
| R3 | Task Identification | Sistem harus memberikan ID yang unik secara otomatis kepada setiap tugas baru dan menetapkan status awal tugas sebagai To Do. |
| R4 | View Tasks | Sistem harus memungkinkan pengguna melihat seluruh tugas yang tersimpan beserta ID, judul, mata kuliah, deadline, prioritas, dan status pengerjaannya. |
| R5 | Update Task | Sistem harus memungkinkan pengguna memperbarui informasi tugas berdasarkan ID, meliputi judul, mata kuliah, deskripsi, deadline, prioritas, dan status pengerjaan. |
| R6 | Delete Task | Sistem harus memungkinkan pengguna menghapus tugas berdasarkan ID setelah pengguna memberikan konfirmasi penghapusan. |
| R7 | Search Task | Sistem harus memungkinkan pengguna mencari tugas berdasarkan kata kunci pada judul atau nama mata kuliah. Pencarian tidak membedakan huruf besar dan kecil. |
| R8 | Filter Tasks | Sistem harus memungkinkan pengguna menyaring daftar tugas berdasarkan status dan prioritas. Pengguna juga dapat menggabungkan beberapa kriteria penyaringan. |
| R9 | Deadline Overview | Sistem harus menampilkan ringkasan tugas berdasarkan kondisi deadline, yaitu Overdue, Due Today, dan Upcoming. |
| R10 | Deadline Classification | Sistem harus mengelompokkan tugas yang belum Completed sebagai Overdue apabila deadline telah lewat, Due Today apabila deadline jatuh pada hari ini, dan Upcoming apabila deadline berada dalam tujuh hari setelah hari ini. |
| R11 | Save Task Data | Sistem harus menyimpan setiap perubahan data tugas, termasuk penambahan, perubahan, dan penghapusan, agar perubahan tersebut tetap tersedia setelah aplikasi ditutup. |
| R12 | Load Task Data | Sistem harus memuat kembali data tugas yang sebelumnya tersimpan ketika aplikasi dijalankan. |
| R13 | Handle Invalid Task ID | Sistem harus menampilkan pesan kesalahan apabila pengguna memasukkan ID tugas yang tidak ditemukan ketika melakukan pembaruan atau penghapusan. |

## Non-Functional Requirements

Non-Functional Requirements menjelaskan kualitas dan batasan yang harus dipenuhi oleh CampusTask dalam menjalankan fungsinya.

| ID | Requirement | Deskripsi |
|---|---|---|
| NFR1 | Reliability | Aplikasi harus mampu menangani input pengguna yang tidak valid tanpa menyebabkan program mengalami crash. Sistem harus memberikan pesan kesalahan yang sesuai. |
| NFR2 | Data Persistence | Data tugas harus tetap tersedia setelah aplikasi ditutup dan dijalankan kembali. |
| NFR3 | Maintainability | Kode program harus disusun secara terstruktur dan menggunakan penamaan fungsi serta variabel yang jelas agar mudah dipahami dan dikembangkan. |