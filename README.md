# 雨林求生 / Jungle Survival AI

面向 AI 与人类的独立 Python 文字生存游戏，受《绿色地狱》启发，非官方项目，数值为模拟设定。

## 开始游戏
需要 Python 3，无第三方依赖。

```sh
python jungle.py --save player.json new
python jungle.py --save player.json help
python jungle.py --save player.json look
```
每次行动使用同一存档路径。完整操作见 [规则手册](jungle_rules.md)。AI 玩家请根据命令输出决策，不查看或修改隐藏存档状态。

## 最新更新
水蛭拔除耗时、毒伤自然代谢、幻影冷却与理智恢复；普通行动倍率0.2，移动按距离结算。保留现有资源、出生点与食物机制。

策划与原版机制顾问：忍柒；程序开发与试玩：许衡。
