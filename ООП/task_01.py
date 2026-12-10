from statistics import mean

from applicants_csv import read_applicants


def main():
    groups = {}
    #Пихаем оценки в кортэж и группируем по полу(row["gender"])
    for row in read_applicants():
        scores = (row["rate_r"], row["rate_m"], row["rate_i"], row["rate_s"])
        groups.setdefault(row["gender"], []).append(scores)

    print(
        f"{'Пол':<8} {'Кол-во':>7} {'Ср.rate_r':>10} {'Ср.rate_m':>10} "
        f"{'Ср.rate_i':>10} {'Ср.rate_s':>10} {'Макс':>5} {'Мин':>5}"
    )
    for gender, scores in groups.items():
        #сбор оценки по каждому предмету, суммы
        rates_r, rates_m, rates_i, totals = zip(*scores)
        print(
            f"{gender:<8} {len(scores):>7} {mean(rates_r):>10.1f} "
            f"{mean(rates_m):>10.1f} {mean(rates_i):>10.1f} "
            f"{mean(totals):>10.1f} {max(totals):>5} {min(totals):>5}"
        )


if __name__ == "__main__":
    main()
