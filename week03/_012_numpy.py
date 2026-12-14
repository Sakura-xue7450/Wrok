'''
    需求：
        1、安装并导入 NumPy。
        2、创建一维、二维和三维数组。
        3、练习 `shape`、`dtype`、索引、切片、均值和最大值。
    流程：
        1、导入
        2、创建申明变量
        3、练习
'''


import numpy as np


def main():
    np_one = np.array([1, 2, 3, 2, 4, 1])   # 一维
    np_two = np.full((2, 3), 5)             # 两行三列
    np_thr = np.zeros((3, 3, 3))            # 三维全零矩阵
    np_eye = np.eye(3)                      # 三阶单位阵
    print(np_one.dtype)
    print(np_two.shape)
    print(np_thr)
    print(np_eye)
    
    np_rev = np_one.reshape(3, -1)          # 转化成三行，注意这里要符合构成矩阵才能转化
    print(np_rev.shape)
    np_rev = np_rev.T                       # 转置
    print(np_rev)
    print(np_rev.sum(axis=1))               # 按照行求和
    print(np_rev.mean())

    np_rev = np_rev * 1.75
    print(np_rev > 2)
    print(np_rev[np_rev > 3])               # 布尔值索引
    
    print(np_rev)
    print(np_rev[:2, 1:3])                  # np_rev 的前两后的后两列
    print(np_rev.max())

    a = np.array([[1, 2, 3], [4, 5, 6]])
    print(a.sum(axis=0))
    print(a.sum(axis=1))
    


if __name__ == "__main__":
    main()