"""CampusTask - Student Assignment Manager (CLI)."""

from __future__ import annotations

import json
from datetime import date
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



def main() -> int:
    """Memeriksa bahwa fondasi penyimpanan JSON dapat dijalankan."""
    try:
        data = load_tasks()
    except (OSError, ValueError) as error:
        print(f"CampusTask tidak dapat memuat data: {error}")
        return 1

    print("CampusTask - Storage Foundation")
    print("Data berhasil dimuat dari tasks.json.")
    print(f"Jumlah task tersimpan: {len(data['tasks'])}")
    print(f"ID berikutnya: {data['next_id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
