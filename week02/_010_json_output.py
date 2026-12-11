'''
    流程：
        1、学习 Git 分支。
        2、在 `feature/json-output` 分支完成 JSON 输出功能。
        3、查看提交历史并合并回主分支。
'''


import json
from pathlib import Path
import argparse
from xmlrpc.client import FastMarshaller


def load_json(path):
    path = Path(path)
    data = []

    try:                            # 路径判断和 JSON 格式判断
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError as e:
        print(f"JSON 路径{path}错误：{e}")
    except json.JSONDecodeError as e:
        print(f"JSON 格式错误：{e}")
        
    return data


def main():
    parser = argparse.ArgumentParser(description="json文件读取")
    parser.add_argument(
        "--input",
        help = "json 路径",
        type=str,
        required=True
    )
    args = parser.parse_args()

    data = load_json(args.input)
    print(data)                  # 不有没有数据，把读取到的内容直接打印出来
    s = json.dumps(data, ensure_ascii=False)
    print(s)                     # 尝试转化成字符串输出
    

if __name__ == "__main__":
    main()