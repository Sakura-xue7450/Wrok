'''
    任务：
        1、完成函数 load_results(path)
        2、完成函数 calculate_success_rate(records)
        3、用 5 条数据、空列表和全部失败数据验证函数
        4、每完成一个函数做一次 Git 提交
'''


import csv
from pathlib import Path


def load_results(path):
    """
    param path: CSV 文件路径
    return: 记录列表
    """

    records = []                # 创建空列表，用于存储读取的记录
    header = []                 # 创建空列表，用于存储表头
    path = Path(path)
    if not path.exists():
        print(f"路径 {path} 不存在")
        return records          # 如果路径不存在，返回空列表
    with open (path, "r", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)    # 创建 CSV 阅读器对象
        if reader is None:              # 如果文件为空，返回空列表
            print(f"文件 {path} 为空")
            return records
        header = next(reader, None)     # 读取表头并且指向下一行，没有则返回 None
        for row in reader:
            records.append(row)         # 将每一行记录添加到列表中
    if header:
        for col in header:
            print(col, end="\t")        # 打印表头
    else:
        print("表头为空")                # 只有表头没有内容的情况
        return records
    print()
    return records


def calculate_success_rate(records):
    """
    :param records: 记录列表
    :return: 成功率
    """
    if not records:
        return 0.0
    success_count = 0
    for record in records:
        if int(record[1]) == 1:         # 判断是否成功，这里注意第2列才是白表是否成功的标志
            success_count += 1
    return success_count / len(records) * 100   # 返回百分比


def main():
    path_suc = "week01/results.csv"
    path_err = "week02/results.csv"
    records = load_results(path_suc)
    if not records:
        print("没有读取到任何记录")
    for record in records:
        for item in record:
            print(item, end="\t")
        print()

    success_rate = calculate_success_rate(records)
    print(f"成功率：{success_rate:.2f}%")


if __name__ == "__main__":
    main()