from applicants_csv import read_applicants

# Названия полей с оценками и соответствующие им названия предметов.
SUBJECTS = (
    ("rate_r", "Русский язык"),
    ("rate_m", "Математика"),
    ("rate_i", "Информатика"),
)


def main():
    # Каждая запись CSV представлена словарём, ключи == заголовки файла.
    applicants = list(read_applicants())

    for field, subject in SUBJECTS:
        # Для текущего предмета сортируем по его оценке и берём первые три записи.
        top = sorted(applicants, key=lambda applicant: applicant[field], reverse=True)[:3]
        print(f"=== {subject} ({field}) ===")
        for rank, applicant in enumerate(top, start=1):
            print(
                f"{rank}. {applicant['last_name']} {applicant['first_name']} "
                f"— {applicant[field]}"
            )


if __name__ == "__main__":
    main()
