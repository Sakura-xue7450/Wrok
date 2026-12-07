'''
    流程：
        1、学习模块、导入和 `if __name__ == "__main__"
        2、把读取、计算、输出放到不同函数
        3、画出函数调用顺序
'''


from pathlib import Path
import csv
from struct import pack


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
    p_sum, p_avg, p_max, p_min = 0, 0, float('-inf'), float('inf')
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


def main():
    path = "week02/calculate_data.csv"
    
    header, data = load_data(path)
    if not data:                    # 没有数据就直接结束，后面就别执行了，当然后面还可以把路径错误的单独处理
        return
    points = calculate_points(data)

    result_print(points)


if __name__ == "__main__":
    main()