'''
    任务：
        1、读取csv中每行及其字段类型
        2、打印字段类型
        3、统计总数和成功数量
'''


import csv
import numpy as np


def main():
    path = "week01/results.csv"
    with open(path, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        print(header[0], header[1], header[2])
        for row in reader:
            print(f"场景：{int(row[0])} 成功与否：{bool(int(row[1]))} 步数：{int(row[2])}")
            print(f"类型：{type(int(row[0]))} {type(bool(int(row[1])))} {type(int(row[2]))}")
        f.seek(0)                               # 回到文件开头
        print(f"总数：{len(list(reader)) - 1}")  # 减去表头

    data = np.loadtxt(
        open("week01/results.csv", "r"),    # 文件路径及读写权限
        delimiter=",",                      # 分割符号
        skiprows=1,                         # 跳过行
        usecols=(0, 1, 2),                  # 读取列
        dtype=int                           # 输出类型
    )
    print(f"总数：{data.shape[0]} 成功数量：{np.sum(data[:, 1])}")


if __name__ == "__main__":
    main()