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


if __name__ == "__main__":
    main(sys.argv[1:])
