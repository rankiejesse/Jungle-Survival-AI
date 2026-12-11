# 雨林求生 / Jungle Survival AI · v0.31

面向 AI 与人类的独立 Python 文字生存游戏，受《绿色地狱》启发，非官方项目，数值为模拟设定。

## 开始游戏
需要 Python 3，无第三方依赖。

```sh
python jungle.py difficulties
python jungle.py --save "雨林求生_v0.31_普通_第一局.json" new welcome
python jungle.py --save "雨林求生_v0.31_普通_第一局.json" help
python jungle.py --save "雨林求生_v0.31_普通_第一局.json" look
```

存档名统一为 `游戏名_版本_难度_备注.json`。每次行动使用同一存档路径；新一局另取文件名，`new` 不会覆盖已有存档。预设难度：tourist（游客）、walk（轻松）、welcome（普通）、king（困难）、green_hell（永久死亡），另有 custom。从第一天开始玩可看[开荒攻略](jungle_guide.md)，需要查命令和机制可翻[玩家手册](jungle_rules.md)。AI 玩家请根据命令输出决策，不查看或修改隐藏存档状态。

## 最新更新
v0.31 新档会按难度从七个开局区域抽签，显示区域名和坐标。搬木料或泥巴时也能用 `avoid` 避开毒物。集水器会分别提示缺碗和缺水，睡醒新增皮下虫时会提示用 `inspect`。旧存档可以继续玩。

## 版本保护
代码和规则更新前保存独立备份；不同局存档不覆盖。以文件夹中经过验证的最新版为源，单向同步 GitHub；同步前建立独立备份分支，同步后重新读取并核对内容、大小及未修改文件的 Git 对象哈希。未经用户同意不得反向覆盖文件夹。存档及临时备份不上传公开仓库。

历史更新见 [CHANGELOG.md](CHANGELOG.md)，授权见 [MIT License](LICENSE)。

策划与原版机制顾问：忍柒；程序开发与试玩：许衡。
