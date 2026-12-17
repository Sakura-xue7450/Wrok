'''
    任务：
        1、故意制造维度不匹配、错误索引和错误类型三种问题。
        2、先打印形状和类型，再逐个修复。
    流程：
        1、直接输入路径读取图像
        2、制造错误并修复
'''


import cv2 as cv
from pathlib import Path


def main():
    path = "image/img_smaller.jpg"
    img = cv.imread(path)

    print(img.shape)
    print(img.dtype)

    # 维度不匹配，reshape需要前后像素时一样的，都整除 2 维度就部匹配了，所以要写成 -1 自动计算
    # bad_img = img.reshape(img.shape[0] // 2, img.shape[1] // 2, 3)
    good_img = img.reshape(img.shape[0] // 2, -1, 3)

    # 错误索引，这张图片的通道只有三个，取第四个就会报错
    # bad_channel = img[:, :, 4]
    good_channel = img[:, :, 1]
    print(good_channel[0, 0])

    # 类型错误，路径要 str 类型的，而 Path 并不是，需要转换 
    # cv.imwrite(1, img) 
    cv.imwrite(str(Path("image/text.jpg")), img)

    cv.imshow('image', good_img)
    cv.waitKey(0)
    cv.destroyAllWindows()


if __name__ == "__main__":
    main()