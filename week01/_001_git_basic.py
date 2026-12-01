'''
    任务：
        1、定义列表，自己输入数据
        2、统计总数和成功数量
        3、计算成功率
'''


import numpy as np


def main():
    records = [
        {"eposode": 1, "success": 1},
        {"eposode": 2, "success": 0},
        {"eposode": 3, "success": 1},
    ]

    success = [item for item in records if item["success"] == 1]
    print(success[0])
    success_rate = len(success) / len(records)
    print(f"Success rate: {success_rate:.1%}")

    count = 0
    for item in success:
        if item["success"] == 1:
            count += 1
    rate = count / len(records)
    print(f"Success rate: {rate:.1%}")


if __name__ == "__main__":
    main()