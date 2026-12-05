'''
    流程：
        1、从空白文件重新写一个最小统计程序
        2、输出总数、成功数、成功率和平均路径长度
'''


import csv
from pathlib import Path


def load_results(path):
    records = []
    header = []
    path = Path(path)                   

    if not path.exists():                    # 先判断是否有路径错误
        print(f"文件路径 {path} 不存在")
        return records, header

    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)               # 由于下面在使用 next 是会自动判断当前行是否有数据，如果没有数据就会返回 None ，所以这里不需要判断文件是否为空
        header = next(reader, None)          # 读取表头并且指向下一行，没有则返回 None
        for row in reader:                   # 如果只有表头的情况下，这里就相当于遍历了空列表
            records.append(row)
    
    return records, header


def calculate_statistics(records):
    res = {}                                 # 要写这种键值队的用的是字典，不是列表
    step_sum = 0
    suc_sum = 0

    if not records:
        print("文件没有数据")
        return res
    
    res["count"] = len(records)
    for record in records:
        step_sum += int(record[2])           # 统计总步数，注意获取的类型可能是字符串，所以要转换为整数
        if int(record[1]) == 1:
            suc_sum += 1
    res["suc"] = suc_sum
    res["suc_rate"] = suc_sum / res["count"]
    res["avg_steps"] = step_sum / res["count"]
    
    return res    


def main():
    path = "week01/results_rev.csv"

    records, header = load_results(path)
    if records:
        print(header)
        for record in records:
            print(record)
        
    res = calculate_statistics(records)     # 有结果才打印
    if res:
        print(f"总数：{res['count']}, 成功数：{res['suc']}, 成功率：{res['suc_rate']:.2%}, 平均路径长度：{res['avg_steps']:.2f}")


if __name__ == "__main__":
    main()