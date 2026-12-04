'''
    流程：
        1、从空白文件重新写一个最小统计程序
'''


import csv
from pathlib import Path


def load_results(path):
    records = []
    header = []
    path = Path(path)                   

    if not path.exists():                    # 先判断是否有路径错误
        print(f"文件路径{path}不存在")
        return records

    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        if reader is None:
            print("文件为空")
            return records
        header = next(reader, None)          # 读取表头并且指向下一行，没有则返回 None
        for row in reader:                   # 如果只有表头的情况下，这里就相当于遍历了空列表
            records.append(row)
            
    if header:                               # 表头处理，如果表头为 None ,就不打印表头
        for col in header:
            print(col, end="\t")
        print()
    
    return records


def main():
    path = "week01/results_rev.csv"
    records = load_results(path)
    print(records)


if __name__ == "__main__":
    main()