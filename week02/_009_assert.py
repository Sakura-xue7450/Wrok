'''
    流程：
        1、学习断言。
        2、为成功率函数编写正常、全成功、全失败、空列表四个测试。
'''


from pathlib import Path
import csv
import argparse
import json


def load_data(path):
    path = Path(path)
    header = []
    data = []

    try:                                        # 处理路径错误或不存在的异常
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                data.append(row)  
    except FileNotFoundError as e:
        print(f"路径{path}不存在：{e}")
    
    return header, data                         # 无论有没有数据，结果最后都要返回，加载空数据是有意义的


def calculate_points(header, data):
    points = {}
    p_sum, p_max, p_min = 0, float('-inf'), float('inf')
    points_index = -1

    try:                                        # 如果表头为空，那么就说明文件为空，会报 typeerror
        for i, col in enumerate(header):
            if col == "points":
                points_index = i
                break
        if points_index < 0:                    # 文件没有统计列的情况，这里不用断言，列可以不存在
            print("数据统计列不存在")
            return points
    except TypeError as e:                      # 文件为空的情况
        print(f"文件为空：{e}")

    try:                                        # 除数为0表示没有数据，当前前面已经判断国数据了，这里可以不用写
        for row in data:
            p_sum += float(row[points_index])
            p_max = p_max if p_max > float(row[points_index]) else float(row[points_index])
            p_min = p_min if p_min < float(row[points_index]) else float(row[points_index])
        points = {"points_sum": p_sum, "points_avg": p_sum / len(data), "points_max": p_max, "points_min": p_min}
        return points
    except ZeroDivisionError as e:              # 文件没有数据的情况
        print(f"数据为空：{e}") 
    return points                               # 没有数据或者文件的情况


def result_print(points):
    assert points, "没有结果，无需打印！"           # 这里就有必要断言了，因为我外面判定了 points 是有数据才进来的

    print(f"总分：{points['points_sum']:.2f}, 平均分：{points['points_avg']:.2f}, 最高分：{points['points_max']:.2f}, 最低分：{points['points_min']:.2f}")


def save_json(output_path, points):
    path = Path(output_path)

    try:                                        # 这里没必要断言或者判空，用户可能上传空文件也可以保存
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

    args = parser.parse_args()              # 注意输入的 args 已经在输入阶段就判断过了存在性，如需要判断只需要判断正确性即可
    header, data = load_data(args.input)    # header 用于打印表头，暂不使用
    points = calculate_points(header, data) # header 用于找到判定成功的列
    if not points:
        return
    result_print(points)                    # 打印结果

    output_path = args.output               # 得到保存数据的路径
    save_json(output_path, points)          # 保存json

    result = calculate_points(              # 测试函数功能是否符合预期
        ["id", "name", "points"],
        [["1", "a", "10"], ["2", "b", "20"]],
    )
    assert result["points_sum"] == 30
    assert result["points_avg"] == 15

if __name__ == "__main__":
    main()