import sys


def main(argv):
    f = open(argv[-1])
    lines = f.readlines()
    f.close()

    header = lines[0].strip().split(",")

    for name in ["sales", "temperature", "THI", "num_staff"]:
        col = header.index(name)

        # 空のセル(欠損値)を除いて値を集める
        values = []
        for line in lines[1:]:
            cells = line.strip().split(",")
            if cells[col] != "":
                values.append(float(cells[col]))

        mean = sum(values) / len(values)

        # 不偏分散は n - 1 で割る
        total = 0
        for v in values:
            total += (v - mean) ** 2
        var = total / (len(values) - 1)

        print(mean, var, min(values), max(values), sep=",")


def step2(argv):
    f = open(argv[-1])
    lines = f.readlines()
    f.close()

    header = lines[0].strip().split(",")

    rows = []
    for line in lines[1:]:
        rows.append(line.strip().split(","))

    # 天気の欠損値は 1(晴れ)にする
    col = header.index("weather")
    for row in rows:
        if row[col] == "":
            row[col] = "1"

    for name in ["sales", "temperature", "THI", "num_staff"]:
        col = header.index(name)

        values = []
        for row in rows:
            if row[col] != "":
                values.append(float(row[col]))

        mean = sum(values) / len(values)

        for row in rows:
            # 欠損値は平均値にする
            if row[col] == "":
                row[col] = mean
            # 売上以外は 0 以上 1 以下に正規化する
            if name != "sales":
                row[col] = (float(row[col]) - min(values)) / (max(values) - min(values))

    for row in rows:
        print(*row, sep=",")


if sys.argv[1] == "step2":
    step2(sys.argv[1:])
    sys.exit()


if __name__ == "__main__":
    main(sys.argv[1:])
