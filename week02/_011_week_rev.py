'''
    需求：
        1、删除自己对关键 API 的记忆提示，从空白文件实现核心版本。
        2、请 AI 进行代码审查，只接受问题清单，自己修改。
        3、写一页 README，包含安装、运行、输入格式和输出示例。
    流程：
        1、读取 csv 文件，并进行路径文件内容的判断，读取方式的书写
        2、文件的数据处理，文件数据内容的判断
        3、处理结果的保存
        4、读取 json 文件
'''


from cmath import inf
import csv
import argparse
from pathlib import Path
import json


def path_args_get():
    parser = argparse.ArgumentParser(description="本周动漫评分数据读取")

    parser.add_argument(
        "-i",
        "--input",
        help="输入文件路径",
        type=str,
        required=True
    )
    parser.add_argument(
        "-o",
        "--output",
        help="输出文件路径",
        type=str,
        required=True
    )

    args = parser.parse_args()          # 注意这里是函数，需要加括号
    return args                         # 返回参数数据


def load_data(path):
    path = Path(path)                   # 转化成 Path 格式
    head = []
    data = []

    try:
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)      # 读取文件迭代器获取
            head = next(reader, None)   # 表头获取
            for row in reader:
                data.append(row)
        return head, data               # 这里返回的数据头和文件，当然也有可能为空
    except FileNotFoundError as e:
        print(f"路径{path}错误：{e}")    
        return head, data               # 这里返回的是空表头和文件


def data_calculate(head, data):
    records = {}
    tittle_index, score_index, score_sum, score_max = -1, -1, 0.0, float(-inf)
    
    # 检索要统计的数据的完整性
    try:
        for i, col in enumerate(head):
            if str(col) == 'score':
                score_index = i
            if str(col) == "title":
                tittle_index = i
        if tittle_index == -1 or score_index == -1:
            print("统计数据列不存在！")
            return records
    except TypeError as e:
        print("数据错误：", e)
        return records
    
    try:                                # 统计数据，max_index 用来记录最佳作的行索引 
        for i, row in enumerate(data):
            score_sum += float(row[score_index])
            if score_max > float(row[score_index]):
                score_max = score_max
            else:
                score_max = float(row[score_index])
                max_index = i
        records = {"平均分": score_sum / len(data), "最佳作": data[max_index][tittle_index], "最佳作分数": score_max}
        return records
    except ZeroDivisionError as e:
        print("数据不存在：", e)
        return records


def save_json(path, records):
    path = Path(path)

    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(records, f, ensure_ascii=False, indent=2)     # ensure_ascii False才是处理中文
        return True
    except FileNotFoundError as e:
        print("文件不存在：", e)
        return False


def print_json(path):
    path = Path(path)

    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(data)
    except FileNotFoundError as e:
        print("文件不存在：", e)
    except json.JSONDecodeError as e:
        print("JSON 格式错误：", e)


def main():
    # 先进行参数化读取，获取用户输入的路径
    args = path_args_get()
    csv_path = args.input
    json_path = args.output

    # 读取文件,注意路径判断
    head, data = load_data(csv_path)

    # 文件数据处理，找到本周饭局的平均分和最高分番剧
    records = data_calculate(head, data)
    if not records:                         # 没有数据直接返回
        return

    #保存为 json 文件
    saved = save_json(json_path, records)

    # 打印 json 文件里的内容
    if saved:
        print_json(json_path)


if __name__ == "__main__":
    main()