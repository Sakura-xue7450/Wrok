'''
    任务：
        1、故意写错路径，记录完整报错
        2、分别检查当前目录、文件是否存在、传入路径是否正确
        3、制作第一张调试卡
'''


import csv
from pathlib import Path


def main():
    path = Path("week01/results.csv")
    path_err = "week/results.csv"       # 错误路径
    path_suc = "week01/results.csv"     # 正确路径
    path_abs = "/home/xu/work/week01/results.csv"       # 绝对路径
    print("错误相对路径：", Path.exists(Path(path_err)))  # 检查路径是否存在
    print("正确相对路径：", Path.exists(Path(path_suc)))
    print("绝对路径存在：", Path.exists(Path(path_abs)))
    print("绝对路径判断：", Path(path_abs).is_absolute()) # 检查是绝对路径
    print(path.name)                    # 该文件名
    print(path.parent)                  # 该文件所在的上一级
    print(path.cwd())                   # 当前工作目录
    try:
        with open(path_err, "r") as f:
            reader = csv.reader(f)
            header = next(reader)
            print(header[0], header[1], header[2])
            for row in reader:
                print(f"场景：{int(row[0])} 成功与否：{bool(int(row[1]))} 步数：{int(row[2])}")
                # print(f"类型：{type(int(row[0]))} {type(bool(int(row[1])))} {type(int(row[2]))}")
            # f.seek(0)                               # 回到文件开头
            # print(f"总数：{len(list(reader)) - 1}")  # 减去表头
    except FileNotFoundError as e:
        print("文件不存在，请检查路径是否正确！")
        print(e)
    except Exception as e:
        print("发生其他错误，请检查代码！")
        print(e)


if __name__ == "__main__":
    main()