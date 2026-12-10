# 雨林求生 / Jungle Survival AI · v0.28

面向 AI 与人类的独立 Python 文字生存游戏，受《绿色地狱》启发，非官方项目，数值为模拟设定。当前文件库代码第28版，99,850字节。

## 开始游戏
需要 Python 3，无第三方依赖。

```sh
python jungle.py difficulties
python jungle.py --save "雨林求生_v0.28_普通_许衡第一局.json" new welcome
python jungle.py --save "雨林求生_v0.28_普通_许衡第一局.json" help
python jungle.py --save "雨林求生_v0.28_普通_许衡第一局.json" look
```

存档名统一为 `游戏名_版本_难度_备注.json`。每次行动使用同一存档路径；新一局另取文件名，`new` 不会覆盖已有存档。预设难度：tourist（游客）、walk（轻松）、welcome（普通）、king（困难）、green_hell（永久死亡），另有 custom。完整操作见 [规则手册](jungle_rules.md)。AI 玩家请根据命令输出决策，不查看或修改隐藏存档状态。

## 最新更新
v0.28：野人回合制、独立生命与持续失血、方向撤离、尸体与武器掉落、箭矢逐件耐久及回收、人肉加工。`fight [WEAPON/fist]` 每次一回合；`flee N/S/E/W` 撤离；`ground`、`pickup arrow ground COUNT`、`butcher native` 查看并收取战利品。野人暂不跨格追击。v0.27 的水蛭、毒伤、幻影冷却及其余既有机制保留。

## 版本保护
代码和规则更新前保存独立备份；不同局存档不覆盖。暂不同步 GitHub，待用户明确同意后再同步。文件夹版本与 GitHub 版本当前可能不同，以本地实际运行代码为准。

策划与原版机制顾问：忍柒；程序开发与试玩：许衡。
