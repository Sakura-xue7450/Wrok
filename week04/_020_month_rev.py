'''
    任务：
        1、进行 10 分钟项目讲解。
        2、从空白文件限时 90 分钟重写核心版本。
        3、统计独立完成率，并写第一个月复盘。
    流程：
        1、熟悉项目并讲解一遍
        2、从头开始写多个功能
        3、路径参数读取
        4、数据读取
        5、数据处理
        6、数据保存
'''


import argparse
import logging
import csv
import json
import cv2 as cv
from pathlib import Path


class BasicDataProcss():
    # 这次在外面写一个类用类直接囊括整个项目

    def __init__(self):
        '''
            初始化日志参数 
        '''
        # 创建日志对象
        self.logger = logging.getLogger(__name__)

        logging.basicConfig(
            level=logging.DEBUG, 
            format="[%(levelname)s] %(asctime)s %(name)s %(message)s", 
            datefmt="%Y-%m-%d %H:%M:%S", 
            # 可以考虑输出日志
            # filename="basic_data_procss.log", 
            # filemode="a"
        )

    def path_arg_get(self):
        '''
            用于获取输入的路径参数，包含数据和图片路径的输入
            返回参数类型
        '''
        parser = argparse.ArgumentParser(description="数据处理路径获取")
        parser.add_argument(
            "-i", 
            type=str, 
            help="数据读取路径"
        )
        parser.add_argument(
            "-o", 
            type=str, 
            help="数据保存路径" 
        )
        parser.add_argument(
            "-p", 
            type=str, 
            help="图片读取路径"
        )

        args = parser.parse_args()
        return args

    def data_load(self, args):
        '''
            处理从读取路径获取的数据并返回
        '''
        # data 直接用字典保存即可
        data = {}

        # 路径判断
        if args.i:
            path = Path(args.i)
        else:
            self.logger.warning("未识别到读取路径！")
            return data
        if not path.exists():
            self.logger.error("读取路径错误！")
            return data

        with open(path, 'r', encoding="utf-8") as f:
            # 跳过空格读取
            reader = csv.reader(f, skipinitialspace=True)
            head = next(reader, None)
            # 具体数据内容放到时 body 里
            body = list(reader)
        
        self.logger.info("读取到 %d 条记录", len(body))
        # 没有数据的情况下直接返回空吧，防止 None 作为数据影响判断
        if not head:
            data = []
            return data
        data = {"head" : head, "body" : body}
        return data

    def data_process(self, data):
        '''
            根据读取到的数据计算 SR 和 SPL 并返回
        '''
        self.logger.info("正在处理数据...")
        head = data["head"]
        body = data["body"]
        result = {}
        suc_count = 0
        spl_list = []

        # 这里只是简单判断以下数据的完整性，过程中出现了数据不完整的情况还是需要单独判断
        if len(body) == 0 or len(head) != len(body[0]):
            self.logger.warning("数据不完整！")
            return result

        # 通茶情况下，读取的 csv 数据应该是固定的，所以这里读取数据直接用固定索引了
        # 这样输出索引也可以输出固定索引，减少了不必要的判断，所以这里只用了简单的异常来兜底
        try:
            for row in body:
                if int(row[1]) == 1:
                    suc_count += 1
                spl_list.append(float(row[1]) * (float(row[3]) / max(float(row[2]), float(row[3]))))

            SR = suc_count / len(body)
            SPL = sum(spl_list) / len(spl_list)
            result = {"SR" : SR, "SPL" : SPL}
            return result
        except (ValueError, IndexError) as e:
            self.logger.exception("数据处理失败：%s", e)
            return result

    def data_save(self, data, res, args):
        '''
            将数据和最终的统计结果保存为 json
        '''
        self.logger.info("正在保存数据...")

        assert data, "没有数据！"
        if not data:
            self.logger.warning("没有数据！")
            return None

        # 这里按照逻辑来说，如果读取道路数据，那么 args.i 是正确存在的，所以这里就不判断了
        if not args.o:
            out_dir = Path(args.i).parent
        else:
            out_dir = Path(args.o)
        save_path = str(out_dir / "month_rev.json")

        # 用 payload 字典直接控制输入的内容
        payload = {
            "source" : str(args.i), 
            "records" : len(data.get("body", None)), 
            "data_info" : {
                "head" : data["head"],
                "records" : len(data["body"])
            }, 
            "results" : {
                "SR" : round(res["SR"], 4), 
                "SPL" : round(res["SPL"], 4)
            }
        }

        try:
            with open(save_path, "w", encoding="utf-8") as f:
                # ensure_ascii 参数是 fasle 表示处理中文
                # indent 每次缩进两字符，带还行
                json.dump(payload, f, ensure_ascii=False, indent=2)
            self.logger.info("结果已保存到 %s", save_path)
            return save_path
        except OSError as e:
            self.logger.exception("保存失败：%s", e)
            return None

    def result_print(self, save_path):
        '''
            打印保存的 json 数据
        '''
        path = Path(save_path)
        if not path.exists():
            self.logger.error("保存路径错误！")
            return

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            print(data, end="\n")
            return
        except json.JSONDecodeError as e:
            self.logger.exception("JSON 格式错误：%s", e)

    def img_load(self, args, target):
        '''
            根据路径处理图片，找到所有目标图片，返回图片的路径
        '''
        targets = []
        
        if args.p:
            img_dir = Path(args.p)
        else:
            self.logger.warning("未识别到图片读取路径！")
            return targets

        # 目录判断
        if not img_dir.exists or not img_dir.is_dir():
            self.logger.error("路径错误！")
            return targets
        if not any(img_dir.iterdir()):
            self.logger.warning("空目录！")
            return targets
                 
        for path in img_dir.iterdir():
            # 跳过非目标内容
            if not path.is_file() or path.suffix.lower() not in {".jpg", ".png", ".jpeg"}:
                continue

            # 没有设置目标就默认所有图片
            if not target:
                targets.append(str(path))
            elif str(path.stem) == target:
                targets.append(str(path))
        return targets

    def img_show(self, img_path):
        '''
            根据图片路径读取图片并展示样例
        '''
        if not img_path:
            self.logger.warning("未识别到图片！")
            return False

        # 统一成 list，防止只有一张图片出现维度降低的情况
        if isinstance(img_path, (str, Path)):
            img_path = [img_path]

        for p in img_path:
            img = cv.imread(p)
            if img is None:
                self.logger.warning("图片读取失败：%s", p)
                continue
            print(p, img.shape)

        # 选择一张展示
        img_test = cv.imread(img_path[0])
        cv.imshow("image", img_test)
        # 三秒自动关闭图片
        cv.waitKey(3000)

        return True


def main():
    # 首先创建节点对象用于处理数据
    node = BasicDataProcss()
    
    # 获取路径参数
    args = node.path_arg_get()

    # # 数据加载
    # data = node.data_load(args)
    # # 数据处理
    # if not data:
    #     return
    # result = node.data_process(data)
    # # 数据保存
    # if not result:
    #     return
    # save_path = node.data_save(data, result, args)

    # 数据打印
    # if not save_path:
    #     return
    # node.result_print(save_path)

    # 图片读取
    target = "mrx"
    targets = node.img_load(args, target)

    # 图片展示
    if not targets:
        return
    res = node.img_show(targets)


if __name__ == "__main__":
    main()