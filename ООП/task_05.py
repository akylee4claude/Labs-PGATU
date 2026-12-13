from applicants_csv import read_applicants


class Applicant:
    def __init__(self, last_name, first_name, scores, rate_s):
        self.last_name = last_name
        self.first_name = first_name
        self.scores = scores
        self.rate_s = rate_s

    # Разница между самой высокой и самой низкой оценкой не должна превышать 10.
    def is_balanced(self):
        return max(self.scores) - min(self.scores) <= 10


def main():
    balanced = []

    # Перебираем записи CSV и создаём объекты абитуриентов.
    for row in read_applicants():
        applicant = Applicant(
            row["last_name"],
            row["first_name"],
            (row["rate_r"], row["rate_m"], row["rate_i"]),
            row["rate_s"],
        )

        # Добавляем абитуриента в список, если разница между его оценками не превышает 10.
        if applicant.is_balanced():
            balanced.append(applicant)
    # Сортируем прошедших отбор абитуриентов по убыванию суммы баллов.
    balanced.sort(key=lambda applicant: applicant.rate_s, reverse=True)

    print(f"Сбалансированные - всего: {len(balanced)}")
    for applicant in balanced:
        print(
            f"{applicant.last_name} {applicant.first_name}  "
            f"{applicant.rate_s}  {applicant.scores}"
        )


if __name__ == "__main__":
    main()
