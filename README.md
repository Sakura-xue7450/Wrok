# 机器人学习
## 简介

本项目是个人机器人学习记录，主要包含机器人视觉相关的理论和实践练习
有些配置和环境并没有说明或者没有更新，等后续使用上来补上

## 项目目标

从最基本的开始，直到能够拥有较好的项目完成能力和说明能力

## 环境配置
### 基本环境

ubuntu:
  description: Ubuntu 22.04.5 LTS
  release: 22.04
  codename: jammy
conda: 26.9.4

### 项目环境

```yml
name: robot
channels:
  - defaults
dependencies:
  - python=3.10
  - pip
  - numpy
  - opencv
prefix: /home/xu/miniconda3/envs/robot
```

### 使用方法

创建环境，注意可能出现环境名称重复的情况，直接更换名称即可
```bash
conda env create --file env/environment.yml
conda activate robot
```

由于最新的项目一直在推进，直接找到最新一个的项目运行即可

## 数据格式

到目前为止主要是 csv、json、以及一些基本图片作为输入，然后输出对这些数据的处理的结果
数据输出通常是以 json 的形式保存出来，当然中间过程中也有其他的数据格式，比如字典、列表这些存储格式

## 指标解释

本次主要针对的是机器人项目，所以指标主要是机器人导航的一些参数，比如 SR、SPL等参数

|指标|解释|
|---|---|
|SR|成功率|
|SPL|带权路径长度|

## 测试方法

可以直接使用 logging 查看调试的信息

## 已知限制

对于某些空判断会直接退出 main 函数，但是由于不是整个项目，所以当前的处理方法是合理的
当前对于数据的出俩还是不够稳定，对于数据中出现的各种异常并不能够完全应对，后面遇到问题可以慢慢修改过来

