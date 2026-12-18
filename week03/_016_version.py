'''
    任务：
        1、查看 Python、OpenCV 和 NumPy 版本。
    流程：
        1、导入指定包
        2、打印版本信息
'''


from curses import version

import sys
import cv2 as cv
import numpy as np


def main():
    print("Python:", sys.version.split()[0])
    print("Opencv:", cv.__version__)
    print("Numpy:", np.__version__)


if __name__ == "__main__":
    main()