'''
    任务：
        1、写一个脚本，读取图片目录，输出文件名、尺寸和平均亮度到 CSV。
        2、准备空目录和损坏文件两个异常样例。
    流程：
        1、读取图片目录参数
        2、读取目录内的图片，注意不是图片的内容
        3、把读取的内容保存到 csv
'''


import argparse
import csv
import re
from unittest.mock import DEFAULT
import cv2 as cv
from pathlib import Path


def path_get():
    parser = argparse.ArgumentParser(description="图片目录")
    parser.add_argument("-i", type=str, help="图片输入目录", required=True)
    parser.add_argument("-o", type=str, help="数据输出目录")
    args = parser.parse_args()
    return args


def data_load_save(args):
    img_dir = Path(args.i)
    # 有数据处理成功才算成功
    data = []

    if not img_dir.exists():
        print("目录不存在！")
        return False
    if not img_dir.is_dir():
        print("不是目录！")
        return False
    if not any(img_dir.iterdir()):
        print("空目录")
        return False
    
    for img_path in img_dir.iterdir():
        # 跳过子目录和非目标图片类型
        if not img_path.is_file() or img_path.suffix.lower() not in {".jpg", ".png", ".jpeg"}:
            continue

        try:
            img = cv.imread(str(img_path))
            gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
            mean_birghtness = gray.mean()

            # 直接读取并保存即可
            data.append({
                "name": img_path.name, 
                "width": img.shape[1], 
                "height": img.shape[0], 
                "brightness": mean_birghtness
            })
        except Exception as e:
            print(f"处理图片{img_path.name}出错：{e}")
            continue

    # 没有数据后面都不用保存了
    if not data:
        return False
    
    if args.o:
        out_dir = Path(args.o)
    else:
        out_dir = img_dir

    try:
        with open(str(out_dir / "result.csv"), "w", newline="", encoding="utf-8") as f:
            # 和读取一样，也是先申明迭代器
            writer = csv.writer(f)
            # 写入表头
            writer.writerow(["name", "width", "height", "brightness"])
            for row in data:
                writer.writerow([row["name"], row["width"], row["height"], row["brightness"]])
    except Exception as e:
        print(e)
        return False

    return True


def main():
    # 读取目录参数
    path_arg = path_get()

    # 读取目录文件
    res = data_load_save(path_arg)
    if res:
        print("保存成功！")
    else:
        print("保存失败！")


if __name__ == "__main__":
    main()