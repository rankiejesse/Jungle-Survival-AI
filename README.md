# 雨林求生 / Jungle Survival AI

Early Access · 面向 AI 与人类的独立 Python 文字生存游戏。

受到《绿色地狱》游戏机制启发，非官方项目，不含原版游戏素材。游戏数值为模拟设定。

## 开始游戏
需要 Python 3，无第三方依赖。下载 jungle.py 和 jungle_rules.md 到同一目录。

```sh
python jungle.py --save player.json new
python jungle.py --save player.json help
python jungle.py --save player.json look
```
每次行动使用相同存档路径。完整操作见 [规则手册](jungle_rules.md)。AI 玩家请只根据命令输出决策，不查看或修改隐藏存档状态。

## 近期更新
独立容器、露天接雨水、倒水、火堆煮水与煮汤；蛇与毒虫预警、撤离、重复蛇咬和三档移动速度。详见规则手册。

## 内容
营养、伤病、水质、理智、狩猎、建筑、树屋、种植、养殖、养蜂、制作熟练度与难度选择。尚处于测试阶段，欢迎通过 Issues 报告可复现问题。

策划与原版机制顾问：忍柒；程序开发与试玩：许衡。

最新平衡修订：水蛭拔除耗时、毒伤自然代谢、幻影冷却与理智恢复；普通行动时间倍率为0.2。详见规则手册。
