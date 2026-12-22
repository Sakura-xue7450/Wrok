'''
    需求：
        1、使用 `logging` 记录输入文件、记录数量、跳过的数据和输出位置。
        2、区分正常信息、警告和错误。
        3、完善至少 6 个测试。
        4、在一份真实或模拟的导航日志上运行。
        5、保存一份输出 JSON 和终端截图。
    流程：
        1、导入日志包
        2、写入日志输出点
        3、测试
        4、保存为 json
'''


import csv
import argparse
from math import log
from pathlib import Path
import json
import logging


# 创建 logger 对象
logger = logging.getLogger(__name__)

# 配置 logging 输出信息
logging.basicConfig(
    level=logging.INFO, 
    # 输出内容
    format="[%(levelname)s] %(asctime)s %(name)s %(message)s", 
    # 日期，日期格式严格按照这个来
    datefmt="%Y-%m-%d %H:%M:%S"
)


def path_args_get():
    '''
        返回输入的路径参数，主要包括输入和保存的路径
    '''
    logger.info("开始读取路径参数")

    parser = argparse.ArgumentParser(description="实验样本数据读取")

    parser.add_argument(
        "-i",
        "--input",
        help="文件输入路径",
        type=str,
        required=True
    )
    # 对于保存路径可以选择不输入参数，默认按照原本的输入路径保存
    parser.add_argument(
        "-o",
        "--output",
        help="文件保存路径",
        type=str
    )

    # 注意这里是函数，需要加括号
    args = parser.parse_args()          
    return args 


def load_data(args):
    '''
        根据输入的路径参数读取该路径下的文件数据
    '''
    assert args.input, "文件输入路径错误"
    # 转化成 Path 格式
    path = Path(args.input)                   
    logger.info(f"开始读取输入路径：{path}")
    head = []
    data = []

    # 当然这里也完全可以直接判断路径参数是否正确，用异常捕捉的话更便捷
    # 但是实际应用中我不知道是怎么安排的，可以在检查的时候告诉我
    try:
        with open(path, 'r', encoding='utf-8') as f:
            # 读取文件迭代器获取，skipinitialspace 跳过空格
            reader = csv.reader(f, skipinitialspace=True)      
            # 表头获取
            head = next(reader, None)   
            # 这种写法等价于之前遍历 reader 一行一行写入的方法
            data = list(reader)

        # 这里返回的表头和文件，上面读取表头时没有数据返回的是 None ，统一和数据一样返回空即可
        # 这样以来就可一通过返回值判断文件存在性的问题还是文件数据的问题了
        if not head:
            logger.warning("文件没有数据")
            return [], []
        
        logger.info("读取到 %d 条记录", len(data))
        return head, data  
                 
    except FileNotFoundError as e:
        logger.error(f"路径{path}错误：%s", e)
        # 这里直接返回 None 即可，和空区别开来
        return None, None


def data_calculate(head, data):
    '''
        根据数据计算 SR(成功率)、平均路径长度、SPL(按路径长度加权的成功率)
    '''
    # SR = 成功的样本数 / 总的样本数
    # SPLi = 路径是否成功 * （ 最短路径长度 / 实际路径长度和最短路径长度中的最大值 ）
    # SPL  = 所有样本的 SPLi 的和 / 样本总数

    # 最后的数据保存在列表里
    records = []
    SPLs = []
    suc_index = None
    step_index = None
    short_index = None
    suc_sum = 0
    step_sum = 0
    
    # 检索要统计的数据的完整性，获取到需要统计数据列的索引
    # 我思来想去还是决定把数据统计列的存在性判定删除了
    # 感觉多余了，因为通常这些数据也是自己生成的，是规范的，即使有在访问错误索引是也会有异常兜底

    try:
        for i, col in enumerate(head):
            if str(col) == 'step':
                step_index = i
            # 这种写法和上面写法一样，去掉表头尾
            if col.strip() == "suc":
                suc_index = i
            if col.strip() == "short":
                short_index = i

    except TypeError as e:
        # 要输出具体异常的话要加占位符
        logger.exception("数据异常：%s", e)
        return None
    
    try: 
        for row in data:
            # 数据确实直接返回
            if len(row) != len(head):
                logger.error("数据缺失")
                return None

            # 计算出总的步长
            suc_sum += float(row[suc_index])
            step_sum += float(row[step_index])
            SPLs.append(float(row[suc_index]) * (float(row[short_index]) / max(float(row[short_index]), float(row[step_index]))))

        SR = suc_sum / len(data)
        STEP_AVG = step_sum / len(data)
        SPL = sum(SPLs) / len(SPLs)
        records = [{"SR": SR}, {"STEP_AVG": STEP_AVG}, {"SPL": SPL}]
        logger.info("数据处理完成")
        return records
    
    except ZeroDivisionError as e:
        logger.exception("数据为空：%s", e)
        return None
    # 直接当成异常处理
    except TypeError as e:
        logger.exception("数据不完整：%s", e)
        return None


def save_json(args, records):
    '''
        保存处理数据为 json 文件
    '''
    logger.info("尝试保存数据")
    if not args.output:
        out_dir = Path(args.input).parent
    else:
        out_dir = Path(args.output)
    save_path = str(out_dir / "step_result.json")

    try:
        with open(save_path, 'w', encoding='utf-8') as f:
            # ensure_ascii 处理中文
            json.dump(records, f, ensure_ascii=False, indent=2)     
        logger.info("结果已保存到：%s", save_path)
        return save_path
    except FileNotFoundError as e:
        logger.exception("文件不存在：%s", e)
        return None


def print_json(path):
    '''
        打印 json 文件内容
    '''
    path = Path(path)

    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(data)
    except FileNotFoundError as e:
        logger.exception("文件不存在：%s", e)
    except json.JSONDecodeError as e:
        logger.critical("JSON 格式错误：%s", e)


def main():
    # 先进行参数化读取，获取用户输入的路径
    args = path_args_get()

    # 读取文件,注意路径判断
    head, data = load_data(args)

    if head is None:
        return
    # 文件数据处理，计算 SR 和 SPL
    records = data_calculate(head, data)
    
    # 没有数据直接返回
    if not records:                        
        return
    #保存为 json 文件
    save_path = save_json(args, records)

    # 打印 json 文件里的内容
    if save_path:
        print_json(save_path)


if __name__ == "__main__":
    main()