### 第 4 周　2026-12-21 至 2026-12-26

本周目标是交付第一个可展示的小工具。

#### 周一 && 周二

- 整理目录结构。
- 把 CSV 读取、指标计算、输出和命令行入口分成清晰模块。
- 删除重复代码和无用变量。
- 增加 SR、平均路径长度和一个简化 SPL 计算。
- 给每个指标写公式说明和手算样例。


# 记录018
## 注意点

parser.add_argument("-i", "--input", ...) 两种参数时，访问属性的时候要使用完整的，除非只有短的
csv 文件中不要出现不必要的空格，可能会影响输入输出和数据，当然也可以在读取数据的时候使用跳过空格参数
负数索引也是可以可以成功索引的，不要用他当错误判断
还是要注意数据完整性问题，空数据问题

## 常用命令

- data = list(reader)                     # 等价于之前写的遍历 reader 然后一行行写入 data
- reader = csv.reader(f, skipinitialspace=True)     # 第二个参数可以让不必要的空格不作为内容输入  
- col.strip()                             # 相当于取字符串





#### 周三 && 周四

- 使用 `logging` 记录输入文件、记录数量、跳过的数据和输出位置。
- 区分正常信息、警告和错误。
- 完善至少 6 个测试。
- 在一份真实或模拟的导航日志上运行。
- 保存一份输出 JSON 和终端截图。


# 记录019
## 常用命令

- git remote                               # 列出远程名
- git remote -v                            # 列出远程名和对应 URL
- git remote add origin ...                # 连接远程仓库
- git push -u origin main                  # 推送到远程仓库

## import logging
### 基本概念

logging 是 python 标准库的日志模块，相比与直接 print， logging 可以实现分级别输出调试信息

### 五个级别日志

- logging.debug("调试细节")                 # 10
- logging.info("正常信息")                  # 20
- logging.warning("警告")                  # 30
- logging.error("错误")                    # 40
- logging.critical("严重错误")              # 50

- logging.expection("异常日志")             # 注意这个如果要写内容要加占位符
- logger = logging.getLogger(__name__)     # name 可以用来看出时那个模块输出的日至
- logging.basicConfig()                    # 基本配置，下面是该函数常用参数
    level=logging.DEBUG                    # 级别过滤，只输出该级别及以上级别的日志
    format="%(asctime)s %(name)s %(levelname)s %(message)s"    # 输出格式：时间 级别 名称 内容
    datefmt="%Y-%m-%d %H:%M:%S"            # 日期，年月日时分秒
    filename="app.log"                     # 写到文件(不写则输出到终端)
    filemode="a"                           # 追加(默认)，"w" 是覆盖

## 注意点

区别于一般的 print 注意要输出具体内容要加占位符





#### 周五

- 完善 README。
- 添加项目目标、数据格式、运行命令、指标解释、测试方法和已知限制。
- 用全新环境按 README 重新运行。


# 记录020
## 常用命令

- conda -V (--version)                     # 查看 conda 版本
- lsb_version -a                           # 查看系统版本
- rosversion -d                            # 查看 ros 版本





#### 周六

- 进行 10 分钟项目讲解。
- 从空白文件限时 90 分钟重写核心版本。
- 统计独立完成率，并写第一个月复盘。

月度验收是项目可被他人运行，核心结果正确，Git 有至少 12 次有效提交，累计至少 8 张调试卡。