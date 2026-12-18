#### 周一

- 安装并导入 NumPy。
- 创建一维、二维和三维数组。
- 练习 `shape`、`dtype`、索引、切片、均值和最大值。


# 记录012
## 基本概念

所谓 numpy， 就是科学计算的基本库，核心就是对多维数组的处理

## 常见命令
### 创建

- np.array([1, 2, 3])                   # 直接创建一维数组
- np.array([[2, 2], [3, 4]])            # 直接创建二维数组，注意这里有两个括号
- np.zeros((2, 3))                      # 创建2行3列全0数组，注意里面是小括号
- np.ones((2, 3))                       # 创建2行3列全1数组
- np.full((3, 3), 7)                    # 创建3行3列数组，全部填充7
- np.eye(3)                             # 单位矩阵
- np.arange(1, 10 , 2)                  # 1到10，步长为2的等差数列，类似于range
- np.linspace(0, 1, 5)                  # 0到1的5个等间距点

### 关键属性

- a.shape                               # 形状
- a.ndim                                # 维度
- a.dtype                               # 类型
- a.size                                # 元素总数

### 索引与切片

a = np.array([1, 2, 3], [4, 5, 6])
- a[0, 1]                               # 第0行第1列2，注意是从0开始算的
- a[0]                                  # 第0行
- a[:, 1]                               # 所有行第1列
- a[0:2, 1:3]                           # 第0,1行的第1,2列形成的子矩阵，注意这里是包前不包后
- a[a > 1]                              # 筛选出大于1的，注意a > 1返回的是满足条件的布尔值

### 形状

a = np.arange(6)
- a.reshape(2, 3)                       # 转化成两行三列
- a.reshape(3, -1)                      # 转化成三行n列，-1表示自动计算
- a.T                                   # 矩阵转置
- a.flatten()                           # 拉平，复制，不改动原属组
- a.ravel()                             # 拉平，尽可能返回视图，必要时复制

### 统计

a.sum()                                 # 总合
a.sum(axis=0)                           # 按列求和，压缩行
a.sum(axis=1)                           # 按行求和，压缩列
a.mean()                                # 平均值
a.max() / a.min()                       # 最大/最小
a.std()                                 # 标准差
a.argmax()                              # 最大值的位置索引

## 注意点

注意使用部分函数并不会直接修改该数组的，需要新创建一个数组或者原地修改才会生效
注意什么时候是调用函数，什么时候是使用索引，不要把括号搞混了





#### 周二

- 用 NumPy 重新计算多次实验的成功率和路径长度。
- 对照纯 Python 版本，解释输入和输出差异。


# 记录013
## import numpy as np

data = np.loadtxt(path, delimiter=',', skiprows=1, ndmin=2) 
虽然是 loadtxt 但是也可以读取其他类型

## 注意点

由于 np 直接返回的类型是数组，所以不能直接用他判断有没有数据，需要用他自带的一些函数
相比纯 python 版本， numpy 拥有更多的功能函数可以直接使用
但需要注意他的数据结构通常是数组，所以使用时一定要看清结构
注意返回的空值和正常值的结构是否一致
注意在数据量较少的时候，如果没有固定维度，会发生数据维度降低导致错，比如只要一条数据信息就可能变成一维的

## 调试卡

日期：2026-12-15
任务：读取 results.csv。
情况：出现报错 TypeError: 'int' object is not iterable。
初步诊断：数据类型搞错了。
检查：目标结构的数据类型。
实际原因：把目标本身和目标所拥有的方法搞错了。
如何修改：直接使用数组索引的方法访问数据，而不是写成使用方法的形式。
复核：重新运行，成功解决。

日期：2026-12-15
任务：读取 results.csv。
情况：出现报错 IndexError: invalid index to scalar variable。
初步诊断：数据类型搞错了。
检查：数组的数据结构。
实际原因：当数据只有一条的时候出现维度降低导致索引错误的情况。
如何修改：在读取的时候固定维度。
复核：重新运行，成功解决。





#### 周三

- 学习图像的高度、宽度、通道和 BGR/RGB。
- 使用 OpenCV 读取一张图片并打印 `shape` 和 `dtype`。
- 保存灰度、缩放和画框后的三张图片。


# 记录014
## 基本概念

OpenCV 在 Python 里就是 cv2，核心操作围绕 “图像 = NumPy 数组” 展开

## import cv2
### 常用命令

- img = cv.imread(图片路径)               # 读取，默认通道色彩顺序是 BGR              
- cv.imshow(窗口，图片)                   # 显示
- cv.waitKey(0)                         # 一直等待，没有这个窗口可能只会闪烁以下
- cv.destoryAllWindows                  # 关闭窗口
- cv.resize(图片， 参数)                  # 图片尺寸处理，参数中是先宽后高
- cv.rectangle()                        # 图片，左上角，右下角，颜色，线宽
- cv.imwrite(名称，图片)                  # 保存

### flag

- cv.IMREAD_COLOR                       # 默认 BGR 三通的
- cv.IMREAD_GRAYSCALE                   # 默认灰度单通道
- cv.IMREAD_UNCHANGED                   # 保留透明通道

- img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)      # 通道转换

### 属性

- img.shape                             # 高, 宽, (通道数)
- img.dtype                             # 通常是 uint8
- img.size                              # 像素总数

- img.reshape(图片参数)                  # 注意和 resize 的区别
reshape 改动的数组，严格来说是不会改动图像的，可以还原回去，但是图片过程中看起来可能变化了
resiez 该的的时图片，时直接对图片的尺寸进行改动的

## 注意点

显示图片的参数一定要写
图片尤其要注意通道这个问题，因为图片保存的本质还是 numpy 数组，数组索引很容易出现维度问题
opencv 提供的函数通道顺序有可能和 numpy 的顺序不一致
保存的时候注意类型转换
要使用路径的函数，需要先转换成路径，不要用字符串去访问函数

## 调试卡

日期：2026-12-16
任务：保存图片。
情况：出现报错 AttributeError: 'NoneType' object has no attribute 'parent'。
初步诊断：路径参数搞错了。
检查：save_path 参数。
实际原因：没有把 path 参数转化成路径的数据结构直接调用 parent。
如何修改：转化后再使用。
复核：重新运行，成功解决。





#### 周四

- 故意制造维度不匹配、错误索引和错误类型三种问题。
- 先打印形状和类型，再逐个修复。
- 制作调试卡。


# 记录015
## 调试卡

日期：2026-12-17
任务：改变图片数组。
情况：出现报错 ValueError: cannot reshape array of size 2239488 into shape (324,576,3)。
初步诊断：维度错误。
检查：reshape 函数。
实际原因：像素值不对。
如何修改：自动计算参数。
复核：重新运行，成功解决。

日期：2026-12-17
任务：获取通道数。
情况：出现报错 IndexError: index 4 is out of bounds for axis 2 with size 3。
初步诊断：索引错误。
检查：图像的通道数。
实际原因：图像只有三个通道，而访问时用的索引 3,从零开始也就是第四个通道所以错误。
如何修改：查看通道数量后索引正确的通道。
复核：重新运行，成功解决。

日期：2026-12-17
任务：获取通道数。
情况：出现报错 cv2.error: OpenCV(4.10.0) :-1: error: (-5:Bad argument) in function 'imwrite'。
初步诊断：类型错误。
检查：路径的类型。
实际原因：路径的类型不是字符串。
如何修改：修改成字符串路径。
复核：重新运行，成功解决。





#### 周五

- 学习 conda 环境的创建、激活、安装和导出。
- 查看 Python、OpenCV 和 NumPy 版本。
- 生成依赖文件并在 README 中记录环境步骤。


# 记录016
## 基本概念

所谓 conda ，就是帷幕不同项目创建的隔离的 python 运行空间

## conda
### 基本操作

- conda create --name robot python=3.11   # 创建名为 robot 的 conda 虚拟环境
- conda env list                          # 查看环境
- conda remove --name robot --all         # 删除环境
- conda activate robot                    # 打开 robot 环境
- conda deactivate                        # 退出环境

### 包操作

- conda install                           # 安装包
- conda list                              # 查看包
- conda remove numpy                      # 卸载包
- conda update numpy                      # 更新包

### 导出与复现环境

- conda env export --from-history > 路径文件名      # 导出，--from 参数不包含自动依赖
- conda env create --file environment.yml # 根据文件重建

## 注意点

当前环境已经时 conda 文件
默认导出会有一些相关平台的包，可能会导致在其他环境上安装失败，所以通常 --from-history 参数更安全
conda 导出的包包含 pip 安装的，重建时会用 pip 安装
有些包即使导出来了，也不一定能直接复现，有时还是需要手动安装的





#### 周六

- 写一个脚本，读取图片目录，输出文件名、尺寸和平均亮度到 CSV。
- 准备空目录和损坏文件两个异常样例。
- 完成测试、提交和周复盘。

周验收是能独立解释数组和图像形状，并定位三类形状或类型错误。


# 记录017
## 注意点

