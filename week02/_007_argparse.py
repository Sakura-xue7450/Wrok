'''
    流程：
        1、学习 argparse 的最小用法
        2、使用 python _007_argparse.py calculate_data.csv 运行程序
        3、增加 --output 参数，把统计结果写入 JSON
'''


from pathlib import Path
import csv
import argparse
import json


def load_data(path):
    path = Path(path)
    header = []
    data = []

    if not path.exists():
        print(f"路径{path}不存在")
        return header, data

    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            data.append(row)

    return header, data    


def calculate_points(data):
    if not data:
        return
    
    points = {}
    p_sum, p_max, p_min = 0, float('-inf'), float('inf')
    for row in data:
        p_sum += float(row[2])
        p_max = p_max if p_max > float(row[2]) else float(row[2])
        p_min = p_min if p_min < float(row[2]) else float(row[2])
    points = {"points_sum": p_sum, "points_avg": p_sum / len(data), "points_max": p_max, "points_min": p_min}
    return points


def result_print(points):
    if not points:
        print("数据为空！")
        return

    print(f"总分：{points['points_sum']:.2f}, 平均分：{points['points_avg']:.2f}, 最高分：{points['points_max']:.2f}, 最低分：{points['points_min']:.2f}")


def save_json(output_path, points):
    path = Path(output_path)

    if not points:                          # 数据要确保存在
        return
    if not path.parent.exists():            # 输出目录检测，注意这里是方法，需要加()
        print(f"输出目录{path}不存在")
        return

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(points, f, ensure_ascii=False, indent=2)      # ensure_ascii 中文处理 indent 按行缩进


def main():
    parser = argparse.ArgumentParser(description="文件处理")
    
    parser.add_argument(
        "input", 
        help="文件输入路径", 
        # required=True,                    # 不使用 - 或 -- 时就直接写参数即可，因为这就表示占位置了，所以就默认为 True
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
    if not data:                            # 没有数据就直接结束，后面就别执行了，当然后面还可以把路径错误的单独处理
        return
    points = calculate_points(data)

    result_print(points)                    # 打印结果
    save_json(output_path, points)          # 保存json


if __name__ == "__main__":
    main()