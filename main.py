from pathlib import Path
import sys
from registry import Registry


def show_results(journal):
    width = max([20] + [len(p.fio) for p in journal])
    print(f"{'№':>2} {'ФИО':<{width}} {'Роль':14} "
          f"{'Группа/кафедра':15} Телефон")
    for n, p in enumerate(sorted(journal), 1):
        print(f"{n:2} {p.fio:<{width}} {p.role():14} "
              f"{p.extra():15} {p.masked_phone()}")
    print(f"Принято: {len(journal)} | Отклонено: {len(journal.errors)}")
    for n, reason, line in journal.errors:
        print(f"Строка {n}: {reason}\n  {line}")
    for role, count in sorted(journal.role_stats().items()):
        print(f"{role}: {count}")
    for group, count in sorted(journal.group_stats().items()):
        print(f"{group}: {count}")


def main():
    source = Path(__file__).with_name("anketa.txt")
    if len(sys.argv) > 1:
        source = Path(sys.argv[1])
    journal = Registry()
    try:
        if not journal.load(source):
            print(f"Файл {source.name} не найден")
            return
        show_results(journal)
        journal.save_ok(source.with_name("ok.txt"))
        journal.save_errors(source.with_name("errors.txt"))
        print("Файлы ok.txt и errors.txt сохранены")
    except (OSError, UnicodeError) as error:
        print("Ошибка работы с файлом:", error)


if __name__ == "__main__":
    main()
