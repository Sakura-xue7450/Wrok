'''
    任务：
        1、学习图像的高度、宽度、通道和 BGR/RGB。
        2、使用 OpenCV 读取一张图片并打印 `shape` 和 `dtype`。
        3、保存灰度、缩放和画框后的三张图片。
    流程：
        1、导入图片，注意图片格式与正确性
        2、处理图片
        3、保存图片
'''


import cv2 as cv
from pathlib import Path
import argparse


def path_get():
    parser = argparse.ArgumentParser(description="图片处理")
    parser.add_argument("-i", type=str, required=True, help="图片输入路径")
    # 输出路径就不必要了，没有就不保存
    parser.add_argument("-o", type=str, help="图片输出路径")        

    args = parser.parse_args()
    return args


def img_load(args):
    assert args, "路径参数错误"

    img_path = args.i
    img = cv.imread(img_path)
    if img is None:
        print("读取失败")
        exit()

    return img


def img_save(img, args):
    assert img is not None, "图片读取错误"
    assert args, "路径参数错误"

    save_path = args.o
    # 如果没有写路径参数就直接用输入的路径
    if args.o:                       
        out_dir = Path(args.o).parent
    else:
        out_dir = Path(args.i).parent

    # 窗口参数一定要写
    print(f"高：{img.shape[0]}，宽：{img.shape[1]}")
    print(f"类型：{img.dtype}")
    # 取通道数一定要确保维度
    channels = img.shape[2] if img.ndim == 3 else 1
    print(f"通道数：{channels}")

    img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    img_small = cv.resize(img, None, fx = 0.25, fy = 0.25)
    # interpolation=cv.INTER_AREA 抗锯齿
    # 注意这里面的参数是先宽后高，所以是 shape[1] 在前面
    img_smaller = cv.resize(img, (img.shape[1] // 5, img.shape[0] // 5), interpolation=cv.INTER_AREA)

    # 裁剪，注意这里 crop 用的是 copy 不然直接赋值是视图，会影响原图
    # 这里也是先行后列
    # crop = img[100:300, 200:400].copy() 

    # 画框，图片，左上角，右下角，颜色，线宽
    img_draw = cv.rectangle(img, (50, 50), (300, 200), (0, 255, 0), 3)

    # 路径需要转化成字符串
    cv.imwrite(str(out_dir / 'img_gray.jpg'), img_gray)
    cv.imwrite(str(out_dir / 'img_small.jpg'), img_small)
    cv.imwrite(str(out_dir / 'img_smaller.jpg'), img_smaller)
    cv.imwrite(str(out_dir / 'img_draw.jpg'), img_draw)

    cv.imshow('image', img)          
    cv.waitKey(0)           
    

def main():
    args = path_get()
    img = img_load(args)
    img_save(img, args)


if __name__ == "__main__":
    main()