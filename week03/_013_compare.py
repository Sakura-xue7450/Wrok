'''
    任务：
        1、用 NumPy 重新计算多次实验的成功率和路径长度。
        2、对照纯 Python 版本，解释输入和输出差异。
    流程：
        1、读取文件
        2、计算成功率和路径长度
'''


import numpy as np
from pathlib import Path
import argparse
import csv


def path_read():
    parser = argparse.ArgumentParser(description="文件路径读取")
    parser.add_argument("-i", type=str, help="文件输入路径", required=True)
    
    args = parser.parse_args()
    return args


def data_load(args):
    path = Path(args.i)
    data = np.array(())

    try:
        data = np.loadtxt(path, delimiter=',', skiprows=1, ndmin=2) # 注意这里 ndim 参数很关键
        return data
    except FileNotFoundError as e:
        print("文件或路径错误：", e)
        return data


def result_calculate(data):
    assert len(data) > 0 , "数据不存在"
    suc_count, step_count = 0, 0

    for i in range(data.shape[0]):
        if int(data[i][1]) == 1:
            suc_count += 1
        step_count += int(data[i][2])

    suc_col = data[:, 1]                    # 当然 numpy 还有更加方便的切片方法，结合函数可以快很多
    step_col = data[:, 2]

    print(f"成功率：{suc_count / data.shape[0] * 100:.2f} %，平均路径长度：{step_count / data.shape[0]:.2f}")
    print(f"成功率：{suc_col.mean() * 100:.2f} %，平均路径长度：{step_col.mean():.2f}")


def main():
    args = path_read()
    data = data_load(args)

    if data.size == 0:
        return
    result_calculate(data)
    

if __name__ == "__main__":
    main()