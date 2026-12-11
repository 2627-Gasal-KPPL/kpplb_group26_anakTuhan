"""CampusTask - Student Assignment Manager (CLI)."""

from __future__ import annotations

import json
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any


# Struktur proyek mengikuti docs/04_design.md:
# pmpl-final-campustask/
# ├── tasks.json
# └── src/campustask.py
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "tasks.json"

VALID_PRIORITIES = ("Low", "Medium", "High")
VALID_STATUSES = ("To Do", "In Progress", "Completed")


def default_data() -> dict[str, Any]:
    """Membuat struktur data awal ketika tasks.json belum tersedia."""
    return {"next_id": 1, "tasks": []}


def save_tasks(data: dict[str, Any]) -> bool:
    """Menyimpan data secara lokal. File sementara membantu mengurangi risiko file rusak."""
    temporary_file = DATA_FILE.with_suffix(DATA_FILE.suffix + ".tmp")

    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        temporary_file.write_text(
            json.dumps(data, indent=4, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        temporary_file.replace(DATA_FILE)
        return True
    except OSError as error:
        print(f"Gagal menyimpan data: {error}")
        try:
            temporary_file.unlink(missing_ok=True)
        except OSError:
            pass
        return False


def load_tasks() -> dict[str, Any]:
    """Memuat data tugas. Menghentikan aplikasi jika file yang ada tidak valid."""
    if not DATA_FILE.exists():
        data = default_data()
        if not save_tasks(data):
            raise OSError("File tasks.json tidak dapat dibuat.")
        return data

    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"File {DATA_FILE.name} tidak dapat dibaca atau format JSON-nya rusak.") from error

    if not isinstance(data, dict) or not isinstance(data.get("tasks"), list):
        raise ValueError("Struktur tasks.json tidak sesuai format CampusTask.")

    next_id = data.get("next_id")
    if isinstance(next_id, bool) or not isinstance(next_id, int) or next_id < 1:
        raise ValueError("Nilai next_id pada tasks.json tidak valid.")

    required_fields = {"id", "title", "course", "description", "deadline", "priority", "status"}
    max_id = 0
    used_ids: set[int] = set()
    for task in data["tasks"]:
        if not isinstance(task, dict) or not required_fields.issubset(task):
            raise ValueError("Terdapat data tugas dengan struktur yang tidak valid di tasks.json.")

        task_id = task["id"]
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id < 1:
            raise ValueError("Terdapat Task ID yang tidak valid di tasks.json.")
        if task_id in used_ids:
            raise ValueError("Terdapat Task ID duplikat di tasks.json.")
        used_ids.add(task_id)

        if not isinstance(task["title"], str) or not task["title"].strip():
            raise ValueError("Terdapat judul tugas yang tidak valid di tasks.json.")
        if not isinstance(task["course"], str) or not task["course"].strip():
            raise ValueError("Terdapat nama mata kuliah yang tidak valid di tasks.json.")
        if not isinstance(task["description"], str):
            raise ValueError("Terdapat deskripsi tugas yang tidak valid di tasks.json.")
        if task["priority"] not in VALID_PRIORITIES:
            raise ValueError("Terdapat prioritas tugas yang tidak valid di tasks.json.")
        if task["status"] not in VALID_STATUSES:
            raise ValueError("Terdapat status tugas yang tidak valid di tasks.json.")
        try:
            parsed_deadline = date.fromisoformat(task["deadline"])
            if parsed_deadline.isoformat() != task["deadline"]:
                raise ValueError
        except (TypeError, ValueError) as error:
            raise ValueError("Terdapat deadline yang tidak valid di tasks.json.") from error

        max_id = max(max_id, task_id)

    # Menjaga agar ID baru tidak bertabrakan dengan ID yang sudah tersimpan.
    if data["next_id"] <= max_id:
        data["next_id"] = max_id + 1
        if not save_tasks(data):
            raise OSError("Nilai next_id perlu diperbaiki, tetapi data gagal disimpan.")

    return data


def display_menu() -> None:
    """Menampilkan menu utama CampusTask."""
    print("\n" + "=" * 40)
    print("               CAMPUS TASK")
    print("       Student Assignment Manager")
    print("=" * 40)
    print("\n  [1] Add New Task")
    print("  [2] View All Tasks")
    print("  [3] Update Task")
    print("  [4] Delete Task")
    print("  [5] Search & Filter Tasks")
    print("  [6] Deadline Overview")
    print("\n  [0] Exit")
    print("\n" + "-" * 40)


def pause() -> None:
    """Memberi jeda sebelum kembali ke menu utama."""
    input("\nTekan Enter untuk kembali ke menu...")


def input_non_empty(prompt: str) -> str:
    """Meminta teks yang tidak boleh kosong."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input tidak boleh kosong. Silakan coba lagi.")


def input_deadline(prompt: str = "Deadline (YYYY-MM-DD): ") -> str:
    """Memastikan tanggal valid dan ditulis tepat dalam format YYYY-MM-DD."""
    while True:
        value = input(prompt).strip()
        try:
            parsed_date = date.fromisoformat(value)
            if parsed_date.isoformat() != value:
                raise ValueError
            return value
        except ValueError:
            print("Tanggal tidak valid. Gunakan format YYYY-MM-DD, contoh: 2026-12-10.")


def input_priority(prompt: str = "Priority (Low/Medium/High): ") -> str:
    """Meminta prioritas yang termasuk pilihan resmi CampusTask."""
    valid_options = {item.casefold(): item for item in VALID_PRIORITIES}
    while True:
        value = input(prompt).strip().casefold()
        if value in valid_options:
            return valid_options[value]
        print("Prioritas tidak valid. Pilih Low, Medium, atau High.")


def input_status(prompt: str = "Status (To Do/In Progress/Completed): ") -> str:
    """Meminta status pengerjaan yang valid."""
    valid_options = {item.casefold(): item for item in VALID_STATUSES}
    while True:
        value = input(prompt).strip().casefold()
        if value in valid_options:
            return valid_options[value]
        print("Status tidak valid. Pilih To Do, In Progress, atau Completed.")


def validate_task_data(title: str, course: str, deadline: str, priority: str) -> tuple[bool, str]:
    """Memvalidasi atribut wajib tugas sebelum data disimpan."""
    if not title.strip():
        return False, "Judul tugas wajib diisi."
    if not course.strip():
        return False, "Nama mata kuliah wajib diisi."
    try:
        parsed_date = date.fromisoformat(deadline)
        if parsed_date.isoformat() != deadline:
            return False, "Format deadline harus YYYY-MM-DD."
    except ValueError:
        return False, "Deadline bukan tanggal yang valid."
    if priority not in VALID_PRIORITIES:
        return False, "Prioritas harus Low, Medium, atau High."
    return True, ""


def generate_task_id(data: dict[str, Any]) -> int:
    """Mengambil ID berikutnya dan menaikkan pencacah ID."""
    task_id = data["next_id"]
    data["next_id"] += 1
    return task_id


def find_task_by_id(data: dict[str, Any], task_id: int) -> dict[str, Any] | None:
    """Mencari dan mengembalikan tugas berdasarkan ID."""
    for task in data["tasks"]:
        if task["id"] == task_id:
            return task
    return None


def input_task_id() -> int | None:
    """Membaca ID tugas; mengembalikan None jika input bukan bilangan bulat positif."""
    raw_value = input("Masukkan Task ID: ").strip()
    try:
        task_id = int(raw_value)
        if task_id < 1:
            raise ValueError
        return task_id
    except ValueError:
        print("Task ID harus berupa bilangan bulat positif.")
        return None


def display_tasks(tasks: list[dict[str, Any]]) -> None:
    """Menampilkan daftar tugas dalam bentuk tabel sederhana."""
    if not tasks:
        print("Belum ada tugas yang sesuai untuk ditampilkan.")
        return

    headers = ("ID", "TITLE", "COURSE", "DEADLINE", "PRIORITY", "STATUS")
    widths = (5, 25, 20, 12, 10, 15)

    def format_cell(value: Any, width: int) -> str:
        text = str(value)
        if len(text) > width:
            text = text[: width - 3] + "..."
        return text.ljust(width)

    print("\n" + " | ".join(format_cell(header, width) for header, width in zip(headers, widths)))
    print("-+-".join("-" * width for width in widths))
    for task in tasks:
        values = (
            task["id"],
            task["title"],
            task["course"],
            task["deadline"],
            task["priority"],
            task["status"],
        )
        print(" | ".join(format_cell(value, width) for value, width in zip(values, widths)))


def add_task(data: dict[str, Any]) -> None:
    """Menambahkan tugas baru dan langsung menyimpan perubahan."""
    print("\n========== ADD NEW TASK ==========")
    title = input_non_empty("Task Title    : ")
    course = input_non_empty("Course        : ")
    description = input("Description   : ").strip()
    deadline = input_deadline()
    priority = input_priority()

    is_valid, error_message = validate_task_data(title, course, deadline, priority)
    if not is_valid:
        print(f"Gagal menambahkan tugas: {error_message}")
        return

    task_id = generate_task_id(data)
    new_task = {
        "id": task_id,
        "title": title,
        "course": course,
        "description": description,
        "deadline": deadline,
        "priority": priority,
        "status": "To Do",
    }
    data["tasks"].append(new_task)

    if save_tasks(data):
        print("\nTask successfully added!")
        print(f"Task ID : {task_id}")
        print("Status  : To Do")
    else:
        data["tasks"].pop()
        data["next_id"] -= 1
        print("Tugas tidak ditambahkan karena data gagal disimpan.")


def view_tasks(data: dict[str, Any]) -> None:
    """Menampilkan seluruh tugas yang tersimpan."""
    print("\n========== ALL TASKS ==========")
    display_tasks(data["tasks"])


def update_task(data: dict[str, Any]) -> None:
    """Memperbarui satu atau beberapa atribut tugas berdasarkan ID."""
    print("\n========== UPDATE TASK ==========")
    task_id = input_task_id()
    if task_id is None:
        return

    task = find_task_by_id(data, task_id)
    if task is None:
        print("Task tidak ditemukan.")
        return

    print("\nSelected Task:")
    print(f"Title       : {task['title']}")
    print(f"Course      : {task['course']}")
    print(f"Description : {task['description'] or '-'}")
    print(f"Deadline    : {task['deadline']}")
    print(f"Priority    : {task['priority']}")
    print(f"Status      : {task['status']}")

    print("\nPilih informasi yang ingin diperbarui:")
    print("[1] Title\n[2] Course\n[3] Description\n[4] Deadline\n[5] Priority\n[6] Status\n[0] Cancel")
    choice = input("Select Menu: ").strip()

    updated_task = task.copy()
    if choice == "1":
        updated_task["title"] = input_non_empty("Title baru: ")
    elif choice == "2":
        updated_task["course"] = input_non_empty("Course baru: ")
    elif choice == "3":
        updated_task["description"] = input("Description baru (kosongkan untuk menghapus deskripsi): ").strip()
    elif choice == "4":
        updated_task["deadline"] = input_deadline("Deadline baru (YYYY-MM-DD): ")
    elif choice == "5":
        updated_task["priority"] = input_priority("Priority baru (Low/Medium/High): ")
    elif choice == "6":
        updated_task["status"] = input_status("Status baru (To Do/In Progress/Completed): ")
    elif choice == "0":
        print("Perubahan dibatalkan.")
        return
    else:
        print("Pilihan tidak valid.")
        return

    is_valid, error_message = validate_task_data(
        updated_task["title"],
        updated_task["course"],
        updated_task["deadline"],
        updated_task["priority"],
    )
    if not is_valid:
        print(f"Perubahan gagal: {error_message}")
        return

    original_task = task.copy()
    task.update(updated_task)
    if save_tasks(data):
        print("Task berhasil diperbarui.")
    else:
        task.clear()
        task.update(original_task)
        print("Perubahan dibatalkan karena data gagal disimpan.")


def delete_task(data: dict[str, Any]) -> None:
    """Menghapus tugas setelah ID ditemukan dan pengguna mengonfirmasi."""
    print("\n========== DELETE TASK ==========")
    task_id = input_task_id()
    if task_id is None:
        return

    task = find_task_by_id(data, task_id)
    if task is None:
        print("Task tidak ditemukan.")
        return

    print(f"\nTask: {task['title']} ({task['course']})")
    confirmation = input("Yakin ingin menghapus tugas ini? (y/n): ").strip().casefold()
    if confirmation not in ("y", "yes"):
        print("Penghapusan dibatalkan. Tugas tidak dihapus.")
        return

    original_index = data["tasks"].index(task)
    removed_task = data["tasks"].pop(original_index)
    if save_tasks(data):
        print("Task berhasil dihapus.")
    else:
        data["tasks"].insert(original_index, removed_task)
        print("Tugas tidak dihapus karena perubahan gagal disimpan.")


def search_tasks(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Mencari tugas berdasarkan kata kunci pada judul atau mata kuliah."""
    keyword = input("Masukkan kata kunci (kosongkan untuk melewati): ").strip().casefold()
    if not keyword:
        return data["tasks"][:]

    return [
        task
        for task in data["tasks"]
        if keyword in task["title"].casefold() or keyword in task["course"].casefold()
    ]


def filter_tasks(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Menyaring tugas; kriteria status dan prioritas yang dipilih digabungkan dengan AND."""
    status_map = {item.casefold(): item for item in VALID_STATUSES}
    while True:
        print("\nFilter Status (kosongkan untuk melewati):")
        print(", ".join(VALID_STATUSES))
        status_input = input("Status: ").strip().casefold()
        if not status_input or status_input in status_map:
            break
        print("Status tidak valid. Silakan pilih salah satu status yang tersedia.")

    priority_map = {item.casefold(): item for item in VALID_PRIORITIES}
    while True:
        print("\nFilter Priority (kosongkan untuk melewati):")
        print(", ".join(VALID_PRIORITIES))
        priority_input = input("Priority: ").strip().casefold()
        if not priority_input or priority_input in priority_map:
            break
        print("Prioritas tidak valid. Silakan pilih salah satu prioritas yang tersedia.")

    selected_status = status_map.get(status_input)
    selected_priority = priority_map.get(priority_input)

    results = tasks
    if selected_status:
        results = [task for task in results if task["status"] == selected_status]
    if selected_priority:
        results = [task for task in results if task["priority"] == selected_priority]
    return results


def search_and_filter_menu(data: dict[str, Any]) -> None:
    """Menjalankan pencarian dan penyaringan dalam satu alur."""
    print("\n========== SEARCH & FILTER TASKS ==========")
    results = search_tasks(data)
    results = filter_tasks(results)
    display_tasks(results)


def classify_deadline(task: dict[str, Any], today: date | None = None) -> str | None:
    """Mengelompokkan tugas sesuai deadline; tugas Completed dikecualikan."""
    if task["status"] == "Completed":
        return None

    reference_date = today or date.today()
    deadline = date.fromisoformat(task["deadline"])

    if deadline < reference_date:
        return "Overdue"
    if deadline == reference_date:
        return "Due Today"
    if reference_date < deadline <= reference_date + timedelta(days=7):
        return "Upcoming"
    return None


def show_deadline_overview(data: dict[str, Any]) -> None:
    """Menampilkan tugas Overdue, Due Today, dan Upcoming."""
    print("\n========== DEADLINE OVERVIEW ==========")
    today = date.today()
    categories = ("Overdue", "Due Today", "Upcoming")

    for category in categories:
        print(f"\n--- {category.upper()} ---")
        matching_tasks = [
            task for task in data["tasks"] if classify_deadline(task, today) == category
        ]
        matching_tasks.sort(key=lambda task: task["deadline"])

        if not matching_tasks:
            print("Tidak ada tugas dalam kategori ini.")
        else:
            for task in matching_tasks:
                print(
                    f"- [ID {task['id']}] {task['title']} "
                    f"| {task['course']} | Deadline: {task['deadline']} "
                    f"| Priority: {task['priority']}"
                )


def main() -> int:
    """Titik masuk utama aplikasi CampusTask."""
    try:
        data = load_tasks()
    except (OSError, ValueError) as error:
        print(f"CampusTask tidak dapat dimulai: {error}")
        print("Periksa file tasks.json sebelum menjalankan aplikasi kembali.")
        return 1

    print("Data tugas berhasil dimuat.")

    actions = {
        "1": add_task,
        "2": view_tasks,
        "3": update_task,
        "4": delete_task,
        "5": search_and_filter_menu,
        "6": show_deadline_overview,
    }

    while True:
        display_menu()
        choice = input("Select Menu: ").strip()

        if choice == "0":
            print("\nTerima kasih telah menggunakan CampusTask. Bye!")
            return 0

        action = actions.get(choice)
        if action is None:
            print("Pilihan tidak valid. Silakan pilih menu 0 sampai 6.")
            continue

        try:
            action(data)
        except (EOFError, KeyboardInterrupt):
            print("\nInput dihentikan. Kembali ke menu utama.")
        pause()


if __name__ == "__main__":
    sys.exit(main())
