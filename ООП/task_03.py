from dataclasses import dataclass

from applicants_csv import read_applicants

# Перечисляем поля абитуриента
@dataclass
class Applicant:
    last_name: str
    first_name: str
    rate_s: int
    gender: str


def main():
    prefix = input("Введите фамилию или её начальные буквы: ").strip().casefold()
    if not prefix:
        print("Введите хотя бы одну букву фамилии.")
        return

    # Создаём список объектов абитуриентов на основе записей CSV.
    applicants = [
        Applicant(row["last_name"], row["first_name"], row["rate_s"], row["gender"])
        for row in read_applicants()
    ]
    #Сравнение нач. букв без регистра
    matches = [
        applicant for applicant in applicants
        if applicant.last_name.casefold().startswith(prefix)
    ]

    # Сортируем найденных абитуриентов по убыванию суммы баллов.
    matches.sort(key=lambda applicant: applicant.rate_s, reverse=True)

    print(f"Найдено: {len(matches)}")
    for applicant in matches:
        print(
            f"{applicant.last_name} {applicant.first_name}  "
            f"{applicant.rate_s}  {applicant.gender}"
        )


if __name__ == "__main__":
    main()
