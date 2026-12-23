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


# 各行を [快晴, 晴れ, 曇り, 雨, 最高気温, 不快指数, スタッフ数, 売上] にして返す
def load_data(path):
    f = open(path)
    lines = f.readlines()
    f.close()

    header = lines[0].strip().split(",")

    rows = []
    for line in lines[1:]:
        cells = line.strip().split(",")
        row = [0, 0, 0, 0]
        row[int(cells[header.index("weather")] or 1)] = 1
        for name in ["temperature", "THI", "num_staff", "sales"]:
            row.append(cells[header.index(name)])
        rows.append(row)

    # 欠損値を平均値にして、売上以外を正規化する
    for col in [4, 5, 6, 7]:
        values = [float(row[col]) for row in rows if row[col] != ""]
        for row in rows:
            if values:
                row[col] = float(row[col] or sum(values) / len(values))
            if col != 7:
                row[col] = (row[col] - min(values)) / (max(values) - min(values))

    return rows


def step3(argv):
    learn = load_data(argv[1])

    # 連立方程式 (A^T A) x = A^T y の表を作る(右端の列が A^T y)
    M = []
    for i in range(7):
        M.append([sum(row[i] * row[j] for row in learn) for j in range(8)])

    # 掃き出し法で解く(右端の列が答えの x になる)
    for i in range(7):
        M[i] = [v / M[i][i] for v in M[i]]
        for k in range(7):
            if k != i:
                M[k] = [a - M[k][i] * b for a, b in zip(M[k], M[i])]

    for row in load_data(argv[2]):
        print(sum(row[j] * M[j][7] for j in range(7)))


if sys.argv[1] == "step3":
    step3(sys.argv[1:])
    sys.exit()


if __name__ == "__main__":
    main(sys.argv[1:])
