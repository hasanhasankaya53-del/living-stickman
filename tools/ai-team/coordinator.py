
#!/usr/bin/env python3
"""
Living Stickman - AI Team Coordinator

ChatGPT ve Claude için ortak görev dosyaları oluşturur.
API anahtarı gerektirmez; iki yapay zekâ arasında otomatik API
iletişimi kurmaz. Ücretsiz, manuel iş birliği akışını hazırlar.
"""

from pathlib import Path
from datetime import datetime, timezone
import argparse
import json

ROOT = Path(__file__).resolve().parents[2]
TASKS_DIR = ROOT / "tools" / "ai-team" / "tasks"


def create_task(title: str, description: str) -> Path:
    TASKS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    task_id = f"task-{timestamp}"
    task_file = TASKS_DIR / f"{task_id}.md"

    content = f"""# {title}

- Görev kimliği: {task_id}
- Oluşturulma: {datetime.now(timezone.utc).isoformat()}
- Proje: Living Stickman
- Durum: Bekliyor

## Görev açıklaması

{description}

## ChatGPT incelemesi

Henüz yapılmadı.

## Claude incelemesi

Henüz yapılmadı.

## Ortak karar

Henüz verilmedi.

## Uygulama ve test sonucu

Henüz yapılmadı.
"""

    task_file.write_text(content, encoding="utf-8")
    return task_file


def list_tasks() -> None:
    if not TASKS_DIR.exists():
        print("Henüz görev oluşturulmamış.")
        return

    files = sorted(TASKS_DIR.glob("task-*.md"))

    if not files:
        print("Henüz görev oluşturulmamış.")
        return

    for file in files:
        print(f"- {file.name}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Living Stickman AI Team Coordinator"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    create_parser = subparsers.add_parser("create")
    create_parser.add_argument("--title", required=True)
    create_parser.add_argument("--description", required=True)

    subparsers.add_parser("list")

    args = parser.parse_args()

    if args.command == "create":
        task_file = create_task(args.title, args.description)
        print(f"Görev oluşturuldu: {task_file.relative_to(ROOT)}")

    elif args.command == "list":
        list_tasks()


if __name__ == "__main__":
    main()
  
