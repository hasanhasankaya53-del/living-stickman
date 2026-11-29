
#!/usr/bin/env python3
"""
Living Stickman - AI Team Review

Görev dosyalarının tamamlanma durumunu kontrol eder.
Yapay zekâların cevaplarını kendisi üretmez veya doğrulamaz.
"""

from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parents[2]
TASKS_DIR = ROOT / "tools" / "ai-team" / "tasks"

REQUIRED_SECTIONS = [
    "## Görev açıklaması",
    "## ChatGPT incelemesi",
    "## Claude incelemesi",
    "## Ortak karar",
    "## Uygulama ve test sonucu",
]


def review_task(task_file: Path) -> bool:
    if not task_file.is_file():
        print(f"HATA: Dosya bulunamadı: {task_file}")
        return False

    content = task_file.read_text(encoding="utf-8")
    missing = [
        section
        for section in REQUIRED_SECTIONS
        if section not in content
    ]

    print(f"\nGörev: {task_file.name}")

    if missing:
        print("Eksik bölümler:")
        for section in missing:
            print(f"- {section}")
        return False

    print("Görev dosyasının bölüm yapısı tamam.")
    print("Not: Bu kontrol, incelemelerin gerçekten yapıldığını doğrulamaz.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Living Stickman görev dosyalarını kontrol eder."
    )
    parser.add_argument(
        "task",
        nargs="?",
        help="Kontrol edilecek görev dosyasının adı."
    )
    args = parser.parse_args()

    if not TASKS_DIR.exists():
        print("Henüz görev klasörü oluşturulmamış.")
        return 1

    if args.task:
        task_file = TASKS_DIR / args.task
        return 0 if review_task(task_file) else 1

    task_files = sorted(TASKS_DIR.glob("task-*.md"))

    if not task_files:
        print("Henüz kontrol edilecek görev yok.")
        return 0

    results = [review_task(file) for file in task_files]
    passed = sum(results)

    print(f"\nSonuç: {passed}/{len(results)} görev dosyası yapısal kontrolden geçti.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
  
