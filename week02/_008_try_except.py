'''
    流程：
        1、学习异常、`try`、`except` 和错误信息
        2、处理文件不存在、CSV 为空、缺少 `success` 列三种情况
'''


from pathlib import Path
import csv
import argparse
import json


def load_data(path):
    path = Path(path)
    header = []
    data = []

    try:
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                data.append(row)

        return header, data    
    except FileNotFoundError as e:
        print(f"路径{path}不存在：{e}")
        return header, data


def calculate_points(header, data):
    points = {}
    p_sum, p_max, p_min = 0, float('-inf'), float('inf')
    points_index = -1

    try:                                        # 如果表头为空，那么就说明文件为空，会报 typeerror
        for i, col in enumerate(header):
            if col == "points":
                points_index = i
                break
        if points_index < 0:                    # 文件没有统计列的情况
            print("数据统计列不存在")
            return points
    except TypeError as e:                      # 文件为空的情况
        print(f"文件为空：{e}")
        return points

    try:                                        # 除数为0表示没有数据，当前前面已经判断国数据了，这里可以不用写
        for row in data:
            p_sum += float(row[points_index])
            p_max = p_max if p_max > float(row[points_index]) else float(row[points_index])
            p_min = p_min if p_min < float(row[points_index]) else float(row[points_index])
        points = {"points_sum": p_sum, "points_avg": p_sum / len(data), "points_max": p_max, "points_min": p_min}
        return points
    except ZeroDivisionError as e:              # 文件没有数据的情况
        print(f"数据为空：{e}")
        return points


def result_print(points):
    if not points:                              # 前面处理的，这里直接返回就行了，不存在数据没必要操作
        return

    print(f"总分：{points['points_sum']:.2f}, 平均分：{points['points_avg']:.2f}, 最高分：{points['points_max']:.2f}, 最低分：{points['points_min']:.2f}")


def save_json(output_path, points):
    path = Path(output_path)

    if not points:                              # 数据要确保存在
        return

    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(points, f, ensure_ascii=False, indent=2)      # ensure_ascii 中文处理 indent 按行缩进
    except FileNotFoundError as e:
        print(f"输出目录{path}不存在：{e}")


def main():
    parser = argparse.ArgumentParser(description="文件处理")
    
    parser.add_argument(
        "input", 
        help="文件输入路径", 
        type=str
    )

    parser.add_argument(
        "--output", 
        help="文件输出路径", 
        required=True,
        type=str
    )

    args = parser.parse_args()
    output_path = args.output
    
    header, data = load_data(args.input)    # header 用于打印表头，暂不使用
    if not header and data:
        return
    points = calculate_points(header, data) # header 用于找到判定成功的列

    result_print(points)                    # 打印结果
    save_json(output_path, points)          # 保存json


if __name__ == "__main__":
    main()