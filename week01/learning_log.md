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