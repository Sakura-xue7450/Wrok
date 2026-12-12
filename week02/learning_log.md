#### 周一

- 学习模块、导入和 `if __name__ == "__main__"`。
- 把读取、计算和输出拆到不同函数。
- 画出函数调用顺序。


# 记录007
## 注意点

字典之间的映射关系是用“：”表示的，别写成“，”了
访问时注意变量名称对应
数据类型别老是忘记转换

## 调试卡

日期：2026-12-07
任务：输出结果。
情况：出现报错 TypeError: 'set' object is not subscriptable。
初步诊断：数据类型错误。
检查：查看那里数据结构可能错。
实际原因：字典的映射关系搞错了，需要用冒号。
复核：重新运行，正确执行。





#### 周二

- 学习 `argparse` 的最小用法。
- 使用 `python analyze.py results.csv` 运行程序。
- 增加 `--output` 参数，把统计结果写入 JSON。


# 记录008
## import argparse

- add_argument                          参数
    1、前面加 - ：简略的标识，运行时要写这个参数的描述(即类似-n)
    2、前面加 -- ：详细的标识，运行时要写这个参数的描述(即类似--num)
    3、前面不加：运行是可以不写该参数的描述，但是参数一定要写因为他已经占据位置了
    4、required：决定的是这个参数的必要性，如果为 True 那么就必须要填写这个参数
- parser = argparse.ArgumentParser()    创建参数对象
- parser.add_argument()                 申明参数
- args = parser.parse_args()            解析命令返回结果
- args.参数                              访问解析的参数内容

## import json

- s = json.dumps(data)                  把 json 对象转换成字符串 s
- obj = json.loads(s)                   把字符串转 s 回 json 对象
- json.dump(obj, f)	                    把数据 obj 写入文件 f
- data = json.load(f)                   读取文件 f 返回给 data

## 注意点

写入文件时，判断路径村不存在不是很重要，可能文件本来就没有，写入也可以创建文件

## 调试卡

日期：2026-12-08
任务：保存结果为 josn 文件。
情况：出现报错 FileNotFoundError: [Errno 2] No such file or directory: 'outpu/result.json'。
初步诊断：输出文件路径错误。
检查：函数内部判断。
实际原因：原本是直接在里面判断路径的，结果直接在参数阶段自己判定了。
复核：重新运行，正确执行。





#### 周三

- 学习异常、`try`、`except` 和错误信息。
- 处理文件不存在、CSV 为空、缺少 `success` 列三种情况。
- 每种情况制作一张调试卡。


# 记录009
## 注意点

path.exists() 是方法要用括号
输入输出目录完整性一定要确保
float('-inf') 表示负无穷，用于寻找最大值时初始化，别写反了
某个类型的异常可能有多种成因，但是如果只在固定的地方出现，那么就可以固定捕获该异常，否则可能只想错误的类别

## 调试卡

日期：2026-12-09
任务：为没有数据的情况添加异常处理。
情况：出现报错 ZeroDivisionError: division by zero。
初步诊断：除数为0，说明数据就是0，可以将此异常作为没有数据的情况。
检查：数据是否存在。
实际原因：没有数据，只有表头。
复核：添加异常处理，正确执行。





#### 周四

- 学习断言。
- 为成功率函数编写正常、全成功、全失败、空列表四个测试。
- 修复测试发现的问题。


# 记录010
## 注意点

所谓断言，就是给开发人员的调试工具，通常可以用来检测开发的功能是否符合预期
如果在运行是设置参数 -O(大写字母O) 就会忽略这些断言，所以对于用户来说没有任何作用
AssertionError: 没有数据！这种错误就是断言呈现出来的错误
对于数据或者文件为空的情况也需要判断，不一定就是错误，空也是有意义的
断言失败会影响程序，正常运行时会抛出

## 调试卡

日期：2026-12-10
任务：统计最后结果。
情况：修改代码逻辑后，发现当没有表头，但有数据列是会报列不存在，但是还是会统计分数。
初步诊断：把返回逻辑放在最后了。
检查：返回逻辑。
实际原因：返回逻辑的问题，没有表头但有数据，原则上不能统计。
复核：添加异常处理，正确执行。





#### 周五

- 学习 Git 分支。
- 在 `feature/json-output` 分支完成 JSON 输出功能。
- 查看提交历史并合并回主分支。


# 记录011
## 常用命令

- git branch                            # 查看本地分支，* 表示当前分支
- git branch -a                         # 包括远程分支
- git branch -v                         # 带最后一次提交信息
- git branch feature                    # 创建分支(只创建，不切换)
- git checkout feature                  # 切换到 feature 分支
- git switch feature                    # 切换到 feature 分支(常用)
- git switch -c feature                 # 创建并切换分支
- git merge feature -m "合并说明"        # feature 分支合并到当前分支
- git branch -d(-D) feature             # 删除已合并的分支，未合并会拒绝(强制删除)
- git push -u origin feature            # 首次推送，建立跟踪关系，origin 远程仓库默认名字

## import json

- s = json.dumps(data)                  把 json 对象转换成字符串 s
- obj = json.loads(s)                   把字符串转 s 回 json 对象
- json.dump(obj, f)	                    把数据 obj 写入文件 f
- data = json.load(f)                   读取文件 f 返回给 data

## 注意点

在分支上的添加提交等操作只针对于该分支
想要合并到哪个分支需要先切换到该分支再合并
切换分支前最好保持工作干净，否则可能导致错误
在使用是注意函数的参数别漏了
不要随意添加提交所有文件 add . 容易提交别的分支的文件
最后的输出部分，无法判断输出的空文件还是文件错误等类型，因为最后都会返回空，先记录下来当前缺陷





#### 周六

- 删除自己对关键 API 的记忆提示，从空白文件实现核心版本。
- 请 AI 进行代码审查，只接受问题清单，自己修改。
- 写一页 README，包含安装、运行、输入格式和输出示例。

周验收是命令行工具可以处理三类错误，至少有 4 个测试和 3 张调试卡。


# 记录011
## 注意点

parse_args() 是函数，注意括号
读取文件权限参数别忘了
同时更新最高分和所在行号时，先用普通 if，分别确认两个变量的值和类型
保存为 json 文件的最基本是保存内容，别最基本的都忘了

# 常记代码

- reader = csv.reader(f)                # 文件读取迭代器    
- header = next(reader, None)           # 表头读取
- with open(path, 'w', encoding='utf-8') as f:          # 文件读写参数别忘了
- json.dump(records, f, ensure_ascii=False, indent=2)   # 保存内容的参数别忘了

## 调试卡

日期：2026-12-12
任务：保存为 json 文件。
情况：报错：TypeError: Object of type PosixPath is not JSON serializable。
初步诊断：代码没记清除，参数写错了。
检查：保存函数。
实际原因：把文件参数写成路径了。
复核：正确执行。