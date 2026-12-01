#### 周一

- 新建学习仓库 `robot_learning`。
- 建立 `week01` 文件夹和 `learning_log.md`。
- 重新手算摸底表第 33 题，运行代码核对 `3 66.7%`。
- 把列表推导式改写成普通 `for` 循环。
- 完成第一次 Git 提交。

完成标准是能解释列表、字典、条件判断、计数和格式化百分比。


# 记录001
## 常见目录

- /             文件系统起点
- /home/xu      个人文件
- /user/bin     系统提供的常用命令
- /etc          系统和软件配置
- /var          日至、缓存等变量数据

## 常见命令

- sudo apt update & sudo apt upgrade -y       更新软件
- sudo apt install                            安装
- wget -c                                     下载，断开可继续
- source ~/.bashrc                            刷新环境
- conda activate / deactivate                 激活/关闭虚拟环境
- conda env list                              展示所有虚拟环境
- conda install                               安装
- git init                                    初始化
- git branch/switch                           创建/切换分支
- git status/diff                             查看当前状态/修改
- git config --global user.email/name         配置邮箱/用户名(标识)
- git config --list                           检查当前用户配置
- git log                                     查看提交记录

## 环境配置问题

~ 表示个人目录  / 表示系统起点目录，自己文件夹是找不到的，需要 Ctrl + L 打开路径进行检索

## 代码

records = [
    {"episode_id": 1, "success": 1},
    {"episode_id": 2, "success": 0},
    {"episode_id": 3, "success": 1},
]
解释：列表里面存放的字典字典,方括号是列表，大括号是字典

successful = [item for item in records if item["success"] == 1]
rate = len(successful) / len(records)
print(len(records), f"{rate:.1%}")
解释：遍历列表，取出字段success为1的索引，统计成功的比例，保留百分比形式的一位小数





#### 周二

- 手工创建 `results.csv`，字段为 `episode_id,success,path_length`，写入 5 条数据。
- 只查 Python 官方文档或搜索关键词，使用标准库 `csv` 读取文件。
- 打印每一行及其字段类型。
- 统计总数和成功数量。

完成标准是能指出 CSV 中读出的数字为什么最初是字符串，并完成类型转换。


# 记录002
## csv文件说明

存放使用逗号个开，所以导致读取的时候也需要这样，所以读出来的都是字符串，需要转化

## 读取方式

- Python标准库可以读取
with open(路径) as 对象:
    遍历

- numpy,pandas都可读取
np.loadtxt(路径，分割符号，跳过行等等...)
同时统计数量是用.shape()更加方便

## 格式书写

printf(f"文字描述{打印数据}")





#### 周三

- 学习相对路径、绝对路径、当前工作目录和 `pathlib.Path`。
- 故意写错路径，记录完整报错。
- 分别检查当前目录、文件是否存在、传入路径是否正确。
- 制作第一张调试卡。

完成标准是在不询问 AI 的情况下定位一次 `FileNotFoundError`。

#### 周四

- 完成函数 `load_results(path)`。
- 完成函数 `calculate_success_rate(records)`。
- 用 5 条数据、空列表和全部失败数据验证函数。
- 每完成一个函数做一次 Git 提交。

完成标准是函数输入输出明确，重复运行结果一致。

#### 周五

- 学习 Git 的 `status`、`add`、`commit`、`diff` 和 `log`。
- 修改一个统计公式，先用 `diff` 检查，再提交。
- 在 VS Code 中设置断点，单步观察计数变量变化。

完成标准是能展示一处代码修改前后的差异，并完成一次断点调试。

#### 周六

- 从空白文件重新写一个最小统计程序。
- 输出总数、成功数、成功率和平均路径长度。
- 先手算结果，再运行程序核对。
- 填写周复盘，记录独立完成率、三个错误和三个新知识。

周验收是程序能运行，结果正确，至少完成 3 次 Git 提交和 2 张调试卡。
