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


# CSVを読み込み、Step 2 の処理をして、7項目のデータ A と売上 y を返す
def load_data(path):
    f = open(path)
    lines = f.readlines()
    f.close()

    header = lines[0].strip().split(",")

    A = []
    y = []
    for line in lines[1:]:
        cells = line.strip().split(",")

        # 天気を「快晴か」「晴れか」「曇りか」「雨か」の4つの 0/1 にする
        weather = cells[header.index("weather")]
        if weather == "":
            weather = "1"
        row = [0, 0, 0, 0]
        row[int(weather)] = 1

        for name in ["temperature", "THI", "num_staff"]:
            row.append(cells[header.index(name)])
        A.append(row)
        y.append(cells[header.index("sales")])

    # 最高気温、不快指数、スタッフ数の欠損値を平均値にして正規化する
    for col in [4, 5, 6]:
        values = []
        for row in A:
            if row[col] != "":
                values.append(float(row[col]))
        mean = sum(values) / len(values)
        for row in A:
            if row[col] == "":
                row[col] = mean
            row[col] = (float(row[col]) - min(values)) / (max(values) - min(values))

    return A, y


def step3(argv):
    A, y = load_data(argv[1])
    B, _ = load_data(argv[2])

    # 学習データの売上の欠損値を平均値にする
    values = []
    for v in y:
        if v != "":
            values.append(float(v))
    for i in range(len(y)):
        if y[i] == "":
            y[i] = sum(values) / len(values)
        y[i] = float(y[i])

    # 連立方程式 (A^T A) x = A^T y を表にする(右端の列が A^T y)
    M = []
    for i in range(7):
        line = []
        for j in range(7):
            line.append(sum(row[i] * row[j] for row in A))
        line.append(sum(A[k][i] * y[k] for k in range(len(A))))
        M.append(line)

    # 掃き出し法で x を求める
    for i in range(7):
        # 割る数が 0 にならないよう、絶対値が最大の行と入れ替える
        p = i
        for k in range(i, 7):
            if abs(M[k][i]) > abs(M[p][i]):
                p = k
        M[i], M[p] = M[p], M[i]

        d = M[i][i]
        for j in range(8):
            M[i][j] /= d
        for k in range(7):
            if k != i:
                m = M[k][i]
                for j in range(8):
                    M[k][j] -= m * M[i][j]

    # 予測値を出力する
    for row in B:
        print(sum(row[j] * M[j][7] for j in range(7)))


if sys.argv[1] == "step3":
    step3(sys.argv[1:])
    sys.exit()


if __name__ == "__main__":
    main(sys.argv[1:])
