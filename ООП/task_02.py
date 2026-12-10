from collections import namedtuple

from applicants_csv import read_applicants

# Именованный кортеж(можем общаться по названиям полей)
Applicant = namedtuple("Applicant", "last_name first_name rate_r rate_m rate_i rate_s")


def main():
    categories = {"Отличники": [], "Хорошисты": [], "Троечники": []}

    for row in read_applicants():
        applicant = Applicant(
            row["last_name"],
            row["first_name"],
            row["rate_r"],
            row["rate_m"],
            row["rate_i"],
            row["rate_s"],
        )
        #Если минимальная оценка достигла порога, то остальные тоже
        lowest_score = min(applicant.rate_r, applicant.rate_m, applicant.rate_i)
        if lowest_score >= 90:
            category = "Отличники"
        elif lowest_score >= 70:
            category = "Хорошисты"
        else:
            category = "Троечники"
        categories[category].append(applicant)

    for category, applicants in categories.items():
        print(f"=== {category} ({len(applicants)}) ===")
        #Сортируем суммы по убыванию в каждой группе
        applicants.sort(key=lambda applicant: applicant.rate_s, reverse=True)
        for applicant in applicants:
            print(f"{applicant.last_name} {applicant.first_name} - {applicant.rate_s}")


if __name__ == "__main__":
    main()
