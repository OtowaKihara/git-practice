import csv
import sys
from decimal import Decimal
from statistics import mean, variance

COLUMNS = ("sales", "temperature", "THI", "num_staff")


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, skipinitialspace=True))


def column_values(rows, name):
    """欠損値(空のセル)を除いた列の値を返す"""
    cells = ((row[name] or "").strip() for row in rows)
    # 売上の分散は大きく、floatの累積誤差が許容誤差に近づくためDecimalで計算する
    return [Decimal(c) for c in cells if c]


def step1(rows):
    """各列の平均値, 不偏分散, 最小値, 最大値を出力する"""
    for name in COLUMNS:
        v = column_values(rows, name)
        stats = (mean(v), variance(v), min(v), max(v))
        print(",".join(f"{x:.10f}" for x in stats))


STEPS = {"step1": step1}


def main(argv):
    # python ./main.py step1 [path_to_csv] (step名は省略可)
    args = list(argv)
    step = args.pop(0) if len(args) == 2 else "step1"
    if len(args) != 1 or step not in STEPS:
        sys.exit("usage: python ./main.py step1 [path_to_csv]")
    STEPS[step](read_csv(args[0]))


if __name__ == "__main__":
    main(sys.argv[1:])
