import sys


# 空のセル(欠損値)を除いて、1列分の値を集める
def get_values(rows, col):
    values = []
    for row in rows:
        if row[col] != "":
            values.append(float(row[col]))
    return values


def step1(header, rows):
    for name in ["sales", "temperature", "THI", "num_staff"]:
        values = get_values(rows, header.index(name))
        mean = sum(values) / len(values)

        # 不偏分散は n - 1 で割る
        total = 0
        for v in values:
            total += (v - mean) ** 2
        var = total / (len(values) - 1)

        print(mean, var, min(values), max(values), sep=",")


def step2(header, rows):
    # 天気の欠損値は 1(晴れ)にする
    col = header.index("weather")
    for row in rows:
        if row[col] == "":
            row[col] = 1

    for name in ["sales", "temperature", "THI", "num_staff"]:
        col = header.index(name)
        values = get_values(rows, col)
        mean = sum(values) / len(values)
        low = min(values)
        high = max(values)

        for row in rows:
            # 欠損値は平均値にする
            if row[col] == "":
                row[col] = mean
            # 売上以外は 0 以上 1 以下に正規化する
            if name != "sales":
                row[col] = (float(row[col]) - low) / (high - low)

    for row in rows:
        result = []
        for name in ["date", "sales", "weather", "temperature", "THI", "num_staff"]:
            result.append(str(row[header.index(name)]))
        print(",".join(result))


def main(argv):
    f = open(argv[-1], encoding="utf-8-sig")
    rows = []
    for line in f:
        rows.append(line.strip().split(","))
    f.close()

    header = rows.pop(0)

    if argv[0] == "step2":
        step2(header, rows)
    else:
        step1(header, rows)


if __name__ == "__main__":
    main(sys.argv[1:])
