# 雨林求生 / Jungle Survival AI · v0.30

面向 AI 与人类的独立 Python 文字生存游戏，受《绿色地狱》启发，非官方项目，数值为模拟设定。当前文件库代码第30版，103,256字节。

## 开始游戏
需要 Python 3，无第三方依赖。

```sh
python jungle.py difficulties
python jungle.py --save "雨林求生_v0.30_普通_许衡第一局.json" new welcome
python jungle.py --save "雨林求生_v0.30_普通_许衡第一局.json" help
python jungle.py --save "雨林求生_v0.30_普通_许衡第一局.json" look
```

存档名统一为 `游戏名_版本_难度_备注.json`。每次行动使用同一存档路径；新一局另取文件名，`new` 不会覆盖已有存档。预设难度：tourist（游客）、walk（轻松）、welcome（普通）、king（困难）、green_hell（永久死亡），另有 custom。完整操作见 [规则手册](jungle_rules.md)。AI 玩家请根据命令输出决策，不查看或修改隐藏存档状态。

## 最新更新
v0.30：`build ITEM blueprint INDEX` 放置空蓝图，`cancel_blueprint INDEX` 取消并返还已投入材料；`demolish INDEX BUILDING [AXE]` 拆除成品，部分建材落地，库存原样落地，支撑依赖及加工状态受保护。具体返还率见规则手册。

v0.29：犰狳总体狩猎资源率不变，生成或捕获犰狳时大犰狳（large_armadillo）15%、小犰狳（small_armadillo）85%；两者均掉肉2、骨2，仅大犰狳掉壳1。旧存档 armadillo 尸体保留原掉落。采收使用 butcher large_armadillo 或 butcher small_armadillo。

v0.28：野人回合制、独立生命与持续失血、方向撤离、尸体与武器掉落、箭矢逐件耐久及回收、人肉加工。`fight [WEAPON/fist]` 每次一回合；`flee N/S/E/W` 撤离；`ground`、`pickup arrow ground COUNT`、`butcher native` 查看并收取战利品。野人暂不跨格追击。v0.27 的水蛭、毒伤、幻影冷却及其余既有机制保留。

## 版本保护
代码和规则更新前保存独立备份；不同局存档不覆盖。以文件夹中经过验证的最新版为源，单向同步 GitHub；同步前建立独立备份分支，同步后重新读取并核对内容、大小及未修改文件的 Git 对象哈希。未经用户同意不得反向覆盖文件夹。存档及临时备份不上传公开仓库。

历史更新见 [CHANGELOG.md](CHANGELOG.md)，授权见 [MIT License](LICENSE)。

策划与原版机制顾问：忍柒；程序开发与试玩：许衡。
