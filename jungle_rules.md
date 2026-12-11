# 雨林求生 v0.29
非官方原创文字改编，游戏数值不是现实生存指南。Python 3 标准库。

当前代码：v0.29（文件库第29版，100,157字节）。以下历史章节保留开发记录；冲突以较新章节及实际代码为准。

运行 `python jungle.py --save "雨林求生_v0.29_普通_许衡第一局.json" new welcome`，之后每次使用相同 --save 路径。`help` 列出命令，`look` 查看资源，`recipes` 查看配方，`bag` 查看背包，`inspect` 检查伤口。查询不耗时。行动自动存档；死亡后不可继续普通行动；非永久死亡难度可用 recover 恢复到最近一次安全床铺睡眠后的检查点。不要读取或编辑存档内部数据来作弊。跨会话需要保存并重新载入 JSON。

存档命名：`游戏名_版本_难度_备注.json`，不同局使用独立文件；游戏版本指创建存档所用的代码版本，备注可记录玩家或测试目的。预设难度代码：tourist（游客）、walk（轻松）、welcome（普通）、king（困难）、green_hell（永久死亡）、custom（自定义）。用 `python jungle.py difficulties` 查询开关。`new` 拒绝覆盖已有存档；同一局后续行动更新同一路径，迁移或阶段备份使用另一个文件名。旧存档保留，不要求重开。代码和规则修改前分别保留独立备份；GitHub 同步暂停，须经用户明确同意才能恢复。

四项营养、生命、精力、理智均为0–100。生命上限为四项营养平均值；缺水为零直接扣血。地图25–53W、16–33S，每格100米，出生点按难度从候选池随机选择，资源按种类及本地库存刷新。正常负重50kg，硬上限65kg。雨会灭无顶火堆。睡地面可能生虫。伤口需 inspect 后 treat 编号 药品；寄生虫可用游戏内 mushroom 缓解。游戏内虚构规则不可用于现实。

建议挑战：活过30天，建立床、屋顶、火堆、集水器、种植箱和陷阱的营地（自定目标，本版无强制结局）。

参考： https://greenhell.fandom.com/wiki/Stats ; https://greenhell.fandom.com/wiki/Consumables ; https://greenhell.fandom.com/wiki/Cooking ; https://greenhell.fandom.com/wiki/Beginner_Guide ; https://greenhell.fandom.com/wiki/Hydration 。机制参考，配方、概率、地图和时间均为简化设计。尚无剧情、多人、完整动物种类、金属加工或原版地图。初版仅进行了启动、采集和查询冒烟测试。

## v0.2 更新（覆盖前文冲突规则）
基础负重50kg，超过后移动变慢，65kg硬上限为本作设计。生命上限为四项营养平均值（本作近似模型），仅缺水直接扣血。寄生虫加速三项食物营养消耗，不加速水分。mushroom 为橙菇减1，blue_mushroom 与 soursop 减2。蛇、蜘蛛毒伤，野人、美洲豹、食蚁兽遭遇；逃离野人时可能损坏营地建筑。概率为本作设计。
制作 torch、drill 后执行 torch 点火（消耗 tinder，持续3小时），queen 捕获女王蜂，ants 采蚁；build beehive 后 colonize，约24小时产一份 honey，采蜜需点火把。
养殖：build pen，craft blowpipe、dart（需要 frog），capture capybara/tapir/peccary/anteater/armadillo 消耗箭和绳，随机性别；feed leaf/banana/crop/nut、water_animals water/dirty_water、clean、pet、breed。成年异性同种且状态良好可繁殖，最多6只。食水耗尽死亡。当前捕获与饲养简化为同地块操作，尚未实现自动繁殖、独立运输、动物疾病、真实物种分布或完整护甲系统。旧存档兼容，首次行动按新生命上限计算。
参考：https://greenhell.fandom.com/wiki/Parasites ; https://greenhell.fandom.com/wiki/Animal_Husbandry ; https://greenhell.fandom.com/wiki/Queen_Bee ; https://greenhell-game.com/728/ 。

## v0.3 扩展
地图扩展为25–53W、16–33S。到达特殊地点自动解锁蓝图；旧存档按已探索坐标迁移。`locations` 查询攻略坐标，`blueprints` 查询已解锁建筑材料，`item ITEM` 查询物品，`recipes` 查询全部配方。`build ITEM stage` 分批投入材料。新增武器配方及简化耐久（每次战斗消耗5），同类武器暂共享耐久记录。新增竹材、泥土、叶类及部分食物。部分建筑目前仅可建造，尚无专属功能；部分材料和数值为文字版自定，并非完整原版数据库。
参考：https://greenhell.fandom.com/wiki/Blueprints 、https://greenhell.fandom.com/wiki/Building

## v0.4 建筑功能
资料：https://greenhell.fandom.com/wiki/Building 、Mud_Mixer、Mud_Water_Filter、Water_Trough、Animal_Husbandry、Beehive（同站）。
`building ITEM` 查询作用。`fuel ITEM` 添柴；`filter_water` 净化一份脏水；`draw_water mud_filter/collector` 取水；`shower` 洗澡。`mixwater water/dirty_water` 加25单位水，`mix` 消耗2泥土1灰烬160水，`bricks` 每次取一块，共6块。`start_dry ITEM`、`smoke ITEM`、`charcoal`、`smelt` 启动加工，`collect_job dry/smoke/charcoal/smelt` 收取。`arm_trap TYPE [BAIT]` 设置陷阱，12小时后 `collect_trap TYPE`。`water_plot`、`fertilize` 管理作物；`fill_trough ITEM` 储存饲料或饮水。蜂蜜每4小时积累一份。框架支撑墙和屋顶；墙优先承受野人破坏。分类架支持 stash/retrieve。加工时间、容量、概率为文字版平衡值，并非全部原版精确数值。旧指令仍保留，部分旧逻辑与新增流程并存。尚无完整多层建筑、独立建筑耐久、自动繁殖、烹饪槽位模拟。

## v0.5 动物养殖
`animal_food` 查询食槽填充量；`leaf_pile palm_leaf` 或 `leaf_pile banana_leaf` 分解叶片；`feed ITEM` / `fill_trough ITEM` 添加饲料，`water_animals water` 或 `dirty_water` 加水。`animals` 查询编号、状态；`pet INDEX` 抚摸；`name_animal INDEX NAME` 命名；`clean` 清理粪便。食槽配方木棍6、绳索4、木板4。水槽露天遇雨补水。动物每小时自动进食、饮水、积累粪便，卫生差会患病，清理后恢复。水豚、西貒、貘自动繁殖，妊娠分别72、72、96小时，成年48小时；信任双方至少95且一方100。围栏容量6。食蚁兽和犰狳暂不繁殖。未知饲料填充值、幼崽成长时间（西貒除外）、疾病阈值及容量为简化设计。暂未实现跟随、跨营地运输及活体陷阱捕获。
参考：https://greenhell.fandom.com/wiki/Animal_Husbandry 和 https://greenhell.fandom.com/wiki/Feeding_Trough

## v0.6 种植系统
参考：https://greenhell.fandom.com/wiki/Plant_Cultivation 、https://greenhell.fandom.com/wiki/Small_Planting_Box 、https://greenhell.fandom.com/wiki/Large_Planting_Box 、https://wikiwiki.jp/grehell/農業 。
`crops` 查询15类作物（种子、种植箱、产物、产量、首次成熟小时、再结果小时，0表示需重新播种）及肥料表；`plots` 查看当前营地各箱编号。`build plot` / `build large_plot` 可重复建造，每箱独立。`seed banana` 等分解果实或药草，`dry_seed ITEM` 干燥花或浆果，12小时后 `collect_seed` 收取；`plant banana 0` 在0号大箱播种香蕉；`water_plot 0 water` 或 `dirty_water` 浇水；`fertilize 0 animal_dung` 施肥；`harvest 0` 收获；一次性作物收获后 `till 0` 翻土。无水暂停生长，不枯死；露天雨水补水，肥料可选并随生长消耗。果树反复结果，药草、根茎、木材等需再播种。腐烂植物按种类提供不同肥效，腐肉不能直接施肥，可投入堆肥箱。`build composter` 后 `compost_add ITEM` 五份有机物装满，24小时后 `compost_collect` 取两份堆肥。作物生长时间、部分产量、堆肥配方及加工时间为文字版平衡值，不保证与原版一致。旧单箱状态在读取时迁移，原存档文件不主动改动。

## v0.7 采收、火、泥巴、占地与树屋（覆盖前文冲突规则）
`harvestables` 查看分解、斧砍、植被收获表；`harvest log` 得木棍4、木板1，`chop log` 得长木棍2、木板1。长木棍→木棍2，木棍→小木棍2，长竹→竹棍2，大石头→石头3，木炭→灰烬1，泥砖→空模3，棕榈叶→小叶堆1；小叶堆12小时后在背包或公共地面干燥成引火物。斧砍需斧头并消耗耐久。`clear INDEX` 砍伐或清理地块并收获资源，未占地的植被72小时再生（自定值）。`ground` 查看公共地面物品及动物尸体；`drop ITEM` / `pickup ITEM` 保留实际物品和腐败时间，超出负重的加工产物落地。`drop ITEM INDEX` 把物品放在指定空地并阻挡建筑，`pickup ITEM INDEX` 取回。`butcher SPECIES` 使用刀具或斧头处理猎物尸体，获得对应肉骨；尸体20小时后仅剩骨、蛆虫（自定值）。鱼可分解鱼肉与鱼骨，腐肉可收获蛆虫。肉类烹饪目前仍合并为通用熟肉。
`light [TINDER]` 用取火器、引火物点燃火堆；`torch [TINDER]` 点燃火把；`fuel ITEM` 添加燃料；`extinguish water/dirty_water` 消耗一份水灭火，`extinguish torch` 熄灭火把；火烧尽、雨淋或主动浇灭后用 `fire remains` 取余烬（灰烬1、木炭2，简化值）。`take_mud` 在河边手持一份泥，首次解锁泥砖搅拌器；`drop_mud` 丢弃泥（消失）；`deposit_mud` 放入搅拌器，累计2份后配合灰烬和水 `mix`。手持泥时限制其他行动，旧背包里的泥仍可用于搅拌。
`sites` 查询本坐标地块编号、地形、已建建筑、施工中蓝图及物品；`build ITEM INDEX` 在指定地块施工，`build ITEM stage INDEX` 分批投入材料并保留占地。普通设施不能建在植被、岩石、水面或已占地处；无编号则自动寻找合适位置。水上仅可直接建浮架或水域陷阱，其他设施须先建浮架再建地板；树屋框架仅巨树、树平台仅大树；框架可附加墙、屋顶、地板；泥墙须有木墙。新增木/竹树屋、木/竹树平台、浮架、三角浮架、爬绳、连接桥、梯子。`climb INDEX` 攀上完成的爬绳/梯子，`cross INDEX` 经连接桥去另一树平台，`descend` 返回地面。既有营地首次使用地块时迁移旧建筑，旧存档不主动覆盖。
限制：地块是抽象空间而非连续3D地图；每个坐标的生产设施仍共享营地状态，遮雨、睡眠、战斗等尚未逐地块区分；暂不支持真实三层建筑、逐楼层物品管理和任意桥的几何连接。树屋配方参考社区资料，梯子、爬绳、连接桥等部分材料及砍伐产量、燃烧和再生时间使用自定平衡值。指定地块放置物品的腐败尚未独立推进。测试使用独立临时存档，不修改正式游戏存档。
参考：https://greenhell-game.com/792/ 、https://greenhell.fandom.com/wiki/Log 、https://greenhell.fandom.com/wiki/Stick 、https://greenhell.fandom.com/wiki/Bamboo 、https://greenhell.fandom.com/wiki/Mud 、https://greenhell.fandom.com/wiki/Mud_Mixer 、https://greenhell.fandom.com/wiki/Small_Fire 、https://greenhell.fandom.com/wiki/Small_Leaf_Pile 、https://greenhell.fandom.com/wiki/Blueprints 、https://wikiwiki.jp/grehell/建築/骨組み 、https://greenhell.fandom.com/wiki/Collared_Peccary 。

## v0.8 搬运、负重和收纳（覆盖前文）
- 背包正常负重50kg，文字版保留65kg绝对拾取上限（非原版确认值）；超过50kg移动减速。手持物品独立于背包重量。木棍/竹棍共10，小木棍10，绳索10；武器工具4、刀具1、木板/取火器共4。未模拟二维背包格子。
- 手持同类：原木/竹原木3、长木棍/长竹棍5、香蕉叶/棕榈叶5、大石/青椰子/泥砖1；河泥1且用专门指令。未确认的搬运数量为暂定值。不能混拿不同重物。采伐溢出物品落地，可批量拾取。施工和合成可直接消耗手持材料。
- `carry_rules` 查询搬运规则；`item ITEM` 查询重量及图鉴/估算标签；`storage` 查询独立库存；`pickup log ground 3`、`drop log ground 3`、`stash log stand_log 3`、`retrieve log stand_log 3`。默认数量1。施工使用 `build ITEM stage INDEX`。
- 原木架20（木/竹合计），长棍架20（木/竹合计），木棍架40（木/竹合计），小木棍架50，绳架30，叶架香蕉叶和棕榈叶各30，小篮40件（石、骨、木板、木炭、黑曜石、矿石），大篮混装按20大石/50青椰子/8泥砖的比例计算，武器架9，普通及悬挂货架各9件，箱子50kg且100件（文字版近似），箱子拒绝武器及手持物。各设施每坐标各一座，独立库存。食物存放不停止腐败。新版原版架容量可能不同，采用可查旧图鉴与暂定值。旧存档违规背包大件和旧共享库存迁移到当地地面，不删除。
- 已确认的重量参考 https://greenhell.fandom.com/wiki/Items 和 https://greenhell.fandom.com/wiki/Consumables ；背包 https://greenhell.fandom.com/wiki/Inventory ；新版收纳 https://greenhell-game.com/1075/ 。未核实的重量标为估算（无专门值时0.2kg）。

## v0.9 难度
`python jungle.py --save player.json new welcome` 创建普通难度；`difficulties` 列出预设，`difficulty` 查询当前档。预设 tourist / walk / welcome / king / green_hell。custom 可在开档时指定 nutrition=0/.5/1/1.5、sanity/tribes/predators/environment/permadeath=0/1。旧档默认 welcome。难度没有修改命令。营养倍率和遭遇概率为文字版自定，普通难度不变。非永久死亡模式在安全床铺睡眠后创建恢复点（recover），绿色地狱不可恢复。游客关闭营养、理智及环境伤害模拟。理智和敌人机制仍为简化版。参考 https://greenhell.fandom.com/wiki/Difficulty_Levels 。

## v0.10 工具用途
`tool_uses` 查询用途及持有工具耐久；`clear INDEX [TOOL]` 可指定工具，刀具可砍小树、灌木、棕榈叶、香蕉树、竹丛，大树仍用斧或低效率镐。`chop ITEM [TOOL]` 可用刀、斧、镐加工；`butcher SPECIES [BLADE]` 必须有刀并消耗耐久。`gather iron_ore` 要求镐。`knock_coconut small_stone` 或指定弓/矛，打落两枚青椰子，8小时刷新（文字版设定）；弓消耗箭，石头消耗一枚。`demolish INDEX BUILDING [AXE]` 拆除结构件，不返还材料，支撑件须最后拆除；暂不支持拆除功能设施。保留旧 axe 配方，新增独立简易 stone_axe（小石+木棍）、stone_pickaxe（木棍+石刀+绳）、four_pronged_spear（四叉矛，简化配方）。四叉矛捕鱼有额外成功率。鱼骨可治疗皮下虫。点火支持持有的不同取火器。耐久扣减和捕鱼概率是文字版数值；未模拟投掷轨迹、回收箭矛、逐件工具耐久、真实挖矿洞穴及完整拆除库存迁移。时间参数和正式存档不变。参考 https://greenhell.fandom.com/wiki/Blades 、https://greenhell.fandom.com/wiki/Stone_Blade 、https://greenhell.fandom.com/wiki/Stone_Pickaxe 、https://greenhell.fandom.com/wiki/Beginner_Guide 、https://www.reddit.com/r/GreenHell/comments/1hbpu0u/starter_guide_for_new_players/ 。

## v0.11 制作熟练度及逐件耐久
`skills` 查询通用制作次数、各物品制作次数和下一件预计初始耐久；`bag` / `tool_uses` 显示逐件耐久。制作初始耐久=基础值（25–55，普通工具30）+通用制作次数整除3+同类制作次数×3，上限100；成功制作后才计数。公式为文字版自定，并非原版精确公式。每件工具的耐久与物品绑定，存取、放下、拾取不重置，默认使用同类中耐久最高的一件，归零仅销毁该件。旧存档共享耐久迁移至各件；旧地面或库存中没有记录的工具按100处理。击败野人后随机掉落部落矛、部落弓或部落斧之一，耐久100%，需从地面拾取；部落斧可砍树，部落弓需箭。点火也消耗取火器耐久。尚未实现不同野人职业对应战利品、护甲逐次受击损耗、全部工具用途磨损、地面自然损耗；部落武器概率及重量为自定。参考 https://greenhell.fandom.com/wiki/Crafting_(skill) 、https://greenhell.fandom.com/wiki/Tribal_Axe 、https://greenhell.fandom.com/wiki/Tribal_Bow 。时间流速和正式存档不变。

## v0.12 四肢护甲、卫生和水质
参考 https://greenhell.fandom.com/wiki/Armor 、https://greenhell.fandom.com/wiki/Crafting 、https://greenhell.fandom.com/wiki/Dirt 、https://greenhell.fandom.com/wiki/Water 、https://greenhell.fandom.com/wiki/Parasites 。`armor` 查看配方、四肢装备；`equip_armor leaf_armor left_arm` 装备，`unequip_armor left_arm` 卸下；部位 left_arm/right_arm/left_leg/right_leg。叶甲、木甲、竹甲、骨甲、犰狳甲、金属甲独立制作和记录耐久，装备仍计负重，只有穿戴才防护。相应部位遇撕裂或皮疹时概率阻挡并消耗耐久，归零损坏；毒伤、水蛭和皮下虫不由护甲阻挡。仅大犰狳尸体产甲壳（旧存档未区分的犰狳保留原掉落）；金属甲片使用熔铁、空模、木棍简化制作。防护概率、消耗、金属加工及未核实重量为文字版自定。
脏污0–5，尸体采收增加2，拾取重物、搬运、采泥、泥泞移动增加脏污。晴天不自行降低，露天雨每小时减1、暴雨减2（自定），有营地屋顶则不自动去污；`wash` 在河边洗净，`shower` 使用淋浴器。脏手进食概率感染寄生虫，脏污治疗流血伤口可能感染。`water_quality` 查询当地水质；河流固定随机为污水或不卫生水（地图简化）；`fill river` 用碗收取当地水，`fill rain` 取收集的清洁雨水；`drink water/unsafe_water/dirty_water/river/rain` 饮用，污水增加2寄生虫，不卫生水45%概率增加1（自定）；`boil unsafe_water` 或 `boil dirty_water` 在燃烧火堆旁用碗煮沸；`filter_water unsafe_water` 或 `filter_water dirty_water` 净化。三类水可用于浇灌、搅泥、喂动物和灭火。容器容量与水源种类仍简化，尚未实现逐地块遮雨、游泳清洗和完整水质混装。时间流速、正式存档不变。


## v0.13 卫生、水蛭与理智（覆盖旧规则）
- 普通拾取、采集、搬木材不固定加脏污；采尸+2，采泥+1，搅泥+2，取泥砖每块+.5，手持泥料或雨天泥泞河岸移动+1，地面睡眠每小时+.3，昏倒+2；上限5。雨水沿用露天去污规则，wash/swim 可清零；游泳会判定水蛭。
- move/gather/swim 按地形、天气、暴露时长独立判定水蛭，森林/果树林/河岸/山地每小时风险率 .12/.10/.22/.035，雨天乘1.5；一次1–3条，随机四肢，inspect 后 treat INDEX hand 逐条拔除。
- 新档理智100。基础损耗每小时.2，水蛭每条1，皮下虫每处2，皮疹每处.75，感染每处.5，寄生虫每个.5，失眠每级.5；高难度损耗乘1.5。连续清醒24小时开始失眠，之后每8小时升一级（最多5），睡眠每2小时减一级。地上睡眠每小时理智-.5，床上+2；营地火堆附近非外出行动每小时+1.5；熟肉、熟鱼、蜂蜜+5，干肉+3，生肉-5等。蛆虫清创-3，蚂蚁闭合伤口-2，挑皮下虫-2。
- 理智低于40出现幻听，低于20可能遭遇幻象，0时风险进一步增加；幻象受到攻击消散，不掉战利品，逃离可能受伤。关闭理智的难度不会触发。阈值参考社区攻略，Wiki 明确描述0理智幻觉，具体概率和小时倍率均为文字版自定。
- hygiene 查看卫生/理智/失眠；swim 在河流游泳。叶床仍有较低皮下虫风险，高架原木床无此风险，火堆减半风险。
- 参考：https://greenhell.fandom.com/wiki/Dirt ; https://greenhell.fandom.com/wiki/Leeches ; https://greenhell.fandom.com/wiki/Sanity ; https://greenhell.fandom.com/wiki/Worms ; https://steamcommunity.com/sharedfiles/filedetails/?id=2160645325 。

## v0.14 容器与毒物预警（覆盖旧版容器规则）
- `containers` 列出当地及随身独立容器的编号、位置、容量、水质、食材和完成状态。椰壳 shell / 碗 bowl 容量10，椰子水壶 coconut_bidon 容量40。`drop shell ground 2` 或 `place_container shell ground` 放置空碗；露天雨天自动接清洁水，背包不接水，雨速为文字版自定。`take_container ID` 拾取空碗；有液体的碗需喝完、倒空或转移液体，水壶可以带水装包。`place_container ID ground/fire/bag` 转移已有容器，碗不能盛水装包，水壶不能上火。每个坐标小火堆2槽，石圈或烤架4槽（简化）。
- `place_container coconut_bidon bag` 注册水壶；河边 `fill_container ID river` 取水（碗须在地面），`pour SRC DST [UNITS]` 倒水，保留水质，不混装不同水质，不转移汤；`empty_container ID` 倒空。`drink_container ID` 按实际水量补水、计算寄生虫。燃烧火堆上的碗自动煮沸，累计15分钟；`soup ID ITEM` 向已有清洁水的火上碗加食材，累计15分钟完成。火灭暂停。肉汤、鱼汤、蘑菇汤、骨汤、块根汤及药草汤具备独立效果，部分营养值参考原版，其他为简化值。`wait HOURS` 推进0–10小时。旧 fill 命令停用；其他旧水资源指令暂保留以兼容既有设施及旧档。独立容器水量计入随身水壶重量。当前仍按坐标判定遮雨，不模拟三维摆放；未加入锅及龟壳容器、过滤器直接滴入独立碗等完整联动。
- 蛇、蜘蛛、蝎子出现前有声音提示；普通行动可能立即中招。`move N/S/E/W [careful/normal/run]` 默认速度不变，谨慎行走耗时1.25倍、立即中招概率15%，奔跑耗时0.75倍、概率90%，普通55%（均为模拟设定）。`avoid` 后退离开攻击范围，`strike_hazard` 持矛远距离清除危险；继续停留进行耗时行动，蛇可再次攻击（每次行动最多3口），小毒虫通常只攻击一次。毒伤不消耗护甲耐久且无防御，蛇的伤害和发热高于小毒虫。蜂群/蚂蚁的皮疹仍与毒伤分开处理。游戏数据和概率并非原版精确复刻。
- 参考：https://greenhell.fandom.com/wiki/Coconut_Bowl ; https://greenhell.fandom.com/wiki/Coconut_Bidon ; https://greenhell.fandom.com/wiki/Cooking ; https://greenhell.fandom.com/wiki/Soups ; https://greenhell.fandom.com/wiki/Venom_Wound ; https://greenhell.fandom.com/wiki/Armor ; https://greenhell.fandom.com/wiki/Rash 。

## v0.15 食物保鲜、堆肥、蜂群
- `food_timers` 查询当前背包、地面、储物设施食物的剩余小时及加工槽状态。生肉20h、熟肉48h、熏肉96h、干肉124h、香蕉48h、普通坚果72h、椰肉48h、剥开的巴西坚果仁48h。完整巴西坚果、完整椰子、完整鱼、龟背竹果、罐头和蜂蜜设为不腐烂；其他水果、根茎和蘑菇的未核实期限使用暂定值。背包、地面、箱架和地块物品均结算腐烂，腐肉与可施肥的腐烂植物保留对应类别。旧档已存在的普通食物保留原截止时间；非腐烂食物迁移时取消倒计时。
- `start_dry ITEM` / `smoke ITEM` 加工期间不腐烂；成熟后 `eat_rack dry/smoke` 可直接吃，不论搁置多久；`collect_job dry/smoke` 取下时按成熟后经过时间扣除保质期，超期变腐肉。`cook_slot ITEM` 放在烹饪槽，`eat_cooked INDEX` 直接吃或 `collect_cooked INDEX` 取出后开始倒计时；与容器共用槽位。汤继续保留在碗内不腐烂。保鲜技巧依据社区版本经验，有意简化，不保证原版所有版本一致。整只大型动物尸体仍保留既有20h采收期限。
- 堆肥肥力100%，收取2份堆肥及2份蛆虫（副产量自定）；腐肉可堆肥但不可直接施肥。双臂护甲完整时采集蜂巢/蚁巢不产生皮疹，但受骚扰额外耗时；持点燃火把则安全采集；无防护产生皮疹。蜂群行为按用户提供的原版玩法实现。
- 参考：https://greenhell.fandom.com/wiki/Consumables ; https://greenhell.fandom.com/wiki/Cooking ; https://greenhell.fandom.com/wiki/Brazil_Nut ; https://greenhell.fandom.com/wiki/Plant_Cultivation ; https://www.reddit.com/r/GreenHell/comments/t7zl9q ; https://www.reddit.com/r/GreenHell/comments/wly08m 。


## v0.16 季节与烟雾
- 首20个游戏日为雨季，此后按种子生成15–30天的旱雨季交替；旱季无雨，雨季末48小时降雨减少。天气每6小时确定，长动作跨天气边界分段结算。season 查询当前季节，不显示结束日。旧档按已度过时间自动确定季节。
- 旱季露天容器不接雨，集水器仍以0.15单位/小时缓慢产水。种植箱自然失水，需要人工浇水。20%程序生成河岸视为季节性水源，旱季不能取水或捕鱼；其余河流常年有水。以上概率为文字版简化设定。
- 每个营地独立累计 smoke_exposure：火堆每燃烧1小时增加1，熄火每小时下降0.5，上限72；手持火把不计。根据持续燃烧时间与累计烟雾按小时风险判定野人发现营地，短时点火风险低。发现后保留待处理袭击，玩家返回时触发，24小时内不重复发现；禁用野人的难度不触发。逃跑可能触发原有建筑破坏逻辑。现有营地仅一个共享火堆计时器，尚不支持多个独立火堆叠加烟雾，也不模拟离线立即破坏。

## v0.17 幻觉战斗
- 幻觉敌人任意有效命中即消散，无尸体或战利品；徒手也能命中。攻击仍有原有命中概率，落空则敌人保留并反击，逃跑也可能受到真实伤害（当前必定触发一次反击判定）。反击基础10点伤害并产生流血，沿用护甲判定；可致死。幻觉攻击回合耗时0.1小时，伤害及耗时为文字版自定。
- 修复生命归零后同一行动自然恢复导致复活的问题。真实敌人原有结算不变。


## v0.18 行动时间与自主睡眠（覆盖旧规则）
- 普通行动耗时乘0.6，包括移动、采集、制作、建造、战斗；水蛭暴露时间同步缩短。查询仍不耗时。等待、睡眠、旧版直接晾肉指令及烹饪槽加热等待不缩短；世界生产周期、食物保质期、季节和火堆燃烧时长不变。
- `sleep HOURS` 可指定大于0且不超过8小时的小数时长；`sleep until HH:MM` 指定下一次到达的24小时制时间，跨午夜有效。睡眠不是现实等待，可在短睡后继续行动。
- 每15分钟（最后一段可更短）结算睡眠：精力持续恢复，四项营养、伤病、生命上限、世界生产照常变化，不提供基础生命自然回血。若生命归零立即停止睡眠并死亡。床铺理智收益、地面睡眠风险、失眠和发热恢复沿用原有机制。
- 正式存档兼容，无需重开。时间倍率和最长单次睡眠为文字版自定。


## v0.19 行动耗时、耐久与地图距离（覆盖旧规则）
- 普通行动耗时乘0.2；睡眠、等待、旧版直接晾肉与烹饪槽等待仍按原时长。移动独立按距离结算，不重复乘倍率。
- 每格100米为文字版自定比例，并非原版官方距离。每次正交移动一格，按距离/游戏时钟有效速度×目的地地形倍率×超重倍率计算。谨慎/普通/奔跑有效速度320/400/533.33米每游戏小时，果树林/森林/河岸/山地倍率1/1.2/1.3/1.5，超过50kg按原机制加时。普通无超重移动15/18/19.5/22.5分钟。尚未细化格内距离或斜向移动。
- 工具每次有效使用扣1个百分点耐久；无效命令不扣，狩猎、捕鱼及战斗未命中不扣武器耐久，但弓箭仍消耗箭。工具适用范围、选取优先级、初始耐久及制作熟练度不变；护甲受击耐久独立结算。
- 参考地图坐标说明：https://greenhell.fandom.com/wiki/Map ; https://www.gamepressure.com/green-hell/navigation/zed523 。原版每格实际米数未核实，采用上述自定比例。

## v0.20 地块级遮雨修复（覆盖旧版遮雨规则）

屋顶与竹制庇护所只遮挡自身所在的建筑地块，不再覆盖整个坐标。火堆、晾肉架、种植箱、水槽、泥砖搅拌器按各自建筑地块判定；露天设施正常接受雨水，露天火堆遇雨熄灭。普通地面框架允许直接放一个功能设施，水上及树上仍需地板。已有独立地块的存档无需重开；历史未指定地块的地面容器视为露天。

`place_container shell ground [SITE]` / `place_container ID ground [SITE]` 可指定地块编号；省略编号表示露天。`containers` 输出末尾附地块编号。`shelter INDEX` 选择人物所在的建筑地块，`shelter outside` 回到露天，移动时自动离开该地块。只有露天人物才获得雨水自动清洁效果。生产库存、睡眠和战斗仍以坐标为单位，不模拟连续三维空间。

## v0.21 生命恢复与异常状态（覆盖旧回血规则）

参考 Green Hell 的营养上限、睡眠与病症机制；公开资料未给出精确每小时回血系数，以下为文字版自定平衡值，单位均为每游戏小时。

- 无持续伤害时：清醒 +2，睡眠 +0；生命不能超过四项营养平均值，也不能超过100。
- 流血 -2、毒伤 -3、感染 -2（每处累计）；缺水至0额外 -3。持续伤害期间不自然回血，治疗后恢复。皮下虫、水蛭不直接扣生命，仍影响理智；寄生虫加速营养消耗。
- 发热每点强度额外消耗0.4水分/小时（受营养难度倍率影响），原有精力消耗、睡眠退热及毒伤即时伤害不变。
- 旧存档直接兼容，不补发历史生命、不改变死亡状态。
- 参考：https://greenhell.fandom.com/wiki/Sleeping ; https://greenhell.fandom.com/wiki/Macro_Elements ; https://greenhell.fandom.com/wiki/Fever ; https://wikiwiki.jp/grehell/%E7%97%85%E6%B0%97%E3%83%BB%E7%97%87%E7%8A%B6

## v0.22 睡眠与生命上限

睡眠不主动回血，四项营养正常消耗，实际生命超过营养平均值时降至该上限。进食饮水提高上限，清醒且无持续伤害时每游戏小时自然恢复2点。持续伤害在睡眠中仍生效。旧存档不追溯调整。

## v0.23 原版机制对齐（覆盖前述冲突规则）

- 正常难度基础消耗（每游戏小时，普通活动）：碳水 4/3、脂肪 1、蛋白质 1、水分 2.4；碳水约快 1/3，脂肪与蛋白质相同。活动及难度倍率仍生效。绝对速度为文字版平衡值。
- 寄生虫额外消耗精力，每个每小时 0.3；发热额外降低理智，每点每小时 0.2；感染使发热至少维持在 1（每次结算后可自然退热）。
- 腐败食物改为增加 3 点食物中毒，每点触发一次呕吐，每次四项营养各损失 5（乘营养难度倍率）；清醒每小时消退 1 点，睡眠每小时 2 点。不再直接扣 8 生命或固定增加寄生虫。游客模式关闭食物中毒。
- 单次睡眠最多 8 小时（包括 sleep until），生命上限仍随营养下降；清醒回血 2/小时、睡眠不主动回血，持续伤害保持原规则。status 显示生命上限及食物中毒剩余值。
- 旧档兼容，未记录的食物中毒默认为 0。未取得原版精确回血、病症和水分数值，以上绝对系数均为改编；暂未覆盖所有可致食物中毒的原版食材。
- 参考：https://greenhell.fandom.com/wiki/Macro_Elements ; https://greenhell.fandom.com/wiki/Sleeping ; https://greenhell.fandom.com/wiki/Parasites ; https://greenhell.fandom.com/wiki/Fever ; https://wikiwiki.jp/grehell/%E7%97%85%E6%B0%97%E3%83%BB%E7%97%87%E7%8A%B6

## v0.24 食物数值与加工

`food_values [ITEM]` 查询每份食物的碳水、脂肪、蛋白质、水分、精力、理智、食物中毒、寄生虫及保质期；`food_values soups` 查询汤的营养，水分按实际容器水量。所有指标仍限制在0–100，进食动作本身消耗少量时间。以下是游戏内数值，不是现实营养或食用指南。

- 棕榈坚果脂肪15；巴西坚果脂肪35、碳水1、蛋白质2、理智2。半份椰肉碳水5、脂肪10，整椰子简化为两份椰肉与15水分。香蕉碳水25；橙色果实碳水6、水分8；刺果番荔枝碳水16、水分8、寄生虫-2。龟背竹果实碳水25、蛋白质15、精力10、理智3。蓝菇碳水2、精力10、寄生虫-2；橙杯菇碳水5、寄生虫-1。生木薯/芋头食物中毒+3，烤熟后分别补碳水60/50、精力5。蜂蜜碳水25、理智10；睡莲降低食物中毒1，睡莲汤清除食物中毒；骨汤降低食物中毒3及发热3。
- 水豚、貘、西猯加工后不再统一变成普通肉。`cook`、`cook_slot`、`start_dry`、`smoke`、`collect_job` 保留物种。烤熟/烟熏/晾干的保质期分别为48/96/124游戏小时，精力分别+15/+10/+8，理智+5/+4/+3。
- 旧存档中的普通肉仍按通用食物处理；已经生成的食物过期时刻不追溯修改。通用肉、鱼、罐头、部分菌菇及未独立实现的原版物种仍是改编值；来源不同版本数值冲突时优先英文物品图鉴。未实现原版所有食物及烧焦机制。
- 参考：https://greenhell.fandom.com/wiki/Consumables ; https://greenhell.fandom.com/wiki/Cooking ; https://greenhell.fandom.com/wiki/Capybara_Meat ; https://greenhell.fandom.com/wiki/Tapir_Meat ; https://greenhell.fandom.com/wiki/Peccary_Meat ; https://greenhell.fandom.com/wiki/Cocona_Fruit ; https://greenhell.fandom.com/wiki/Monstera_Deliciosa_Fruit ; https://wikiwiki.jp/grehell/%E8%AA%BF%E7%90%86

## v0.25 野生资源、植被与地图密度（覆盖旧版统一8小时刷新/72小时再生规则）

原版依据：官方 v1.9.1 更新加入树木再生，破坏树桩则不再生；玩家对该版本的五次计时测试约为游戏内4天22小时15分钟。原版种植图鉴及日文攻略确认香蕉、普通坚果、橙色果实分别产5、2、3份；果实类重复收获，根菜、药草及木材类重新播种；缺水停止生长，肥料可选并加速。地图图鉴只提供位置和当地常见植物，未公开每百米资源密度、所有资源的精确刷新时间及生成概率，因此以下野生资源点数量、采集量、时间和作物生长绝对系数为文字版独立平衡值，不宣称原版精确值。

- `resources` 或 `look` 查看当前格可采点数、总点数及最近恢复所需小时；查询不耗时间，不会刷新资源或揭示未探索地图。`RESOURCE_GROUPS` 的每项为（最少点数、最多点数、刷新游戏小时、单次最少产量、单次最多产量），部分地形另有加成。一个资源点耗尽后单独计时，离开/重载不重置；不会累积无限批次。默认固定的种子/坐标分布，不是原版随机刷新算法的完整模拟。
- 木棍/小木棍 12h；石头/小石头、绳索、普通叶、普通蘑菇、羽毛、引火物 24h；大石、香蕉、普通坚果、椰子、橙色果实、蓝菇、普通药草 48h；巴西坚果、刺果番荔枝、木薯、芋头、树脂、铁矿/黑曜石 72h；龟背竹果实、棕榈芯、蜂巢 96h。其他项目见 `resources` 的完整规则表。椰子地面采集与击落共用冷却池；水果依赖对应存活植株/树木，砍掉香蕉树不会额外生成香蕉。
- 可砍树木、棕榈、香蕉植株及竹类留桩再生 120h，灌木48h、石块72h；`remove_stump INDEX` 可永久移除待再生树桩，建造占用后也不再生。棕榈类别在文字版仍合并，不区分原版不同棕榈是否再生；旧档已启动的再生计时保留。
- 捕鱼、狩猎、活捉、陷阱共享本地有限资源池：鱼2–4点/24h，陆生猎物1–3点/48h（山脊0–1）；成功获取才消耗点数，失败不消耗。陷阱检查间隔仍为12h，不保证有收获。泥巴和天然水源保持原版简化机制，不设有限资源库存；动物物种及危险动物仍未实现完整种群模拟。
- 地图仍为25–53W、16–33S，每格边长100m（文字版自定）。不更改原地形生成函数、地点坐标、已生成地块的编号和建筑。未探索地块按地形随机分配不同植被：森林普通树和灌木较多；河边石块和水域较多；竹林集中竹类；山脊石块较多、食物及猎物较少。普通资源点独立于可建造地块，不能把两者的数量相加当作真实植被密度。起点保留旧布局并保证至少一个香蕉、椰子及绷带草药资源点。旧档已探索但尚未生成建筑地块的坐标沿用旧布局，旧版采集记录迁移为统一最近采集时间，再逐点记录。
- 农业保留当前周期（无肥料且持续有水的游戏小时）：香蕉5份72/36h，普通坚果2份72/36h，橙色果实3份48/24h，刺果番荔枝2份72/36h，龟背竹果实1份72/48h；木薯、芋头和草药等48h重新播种；苦木72h、巴西坚果种成小树96h、竹72h。斜线前为首次成熟，后为复产。肥料可使生长速度最高变为1.5倍，缺水停止生长；这些周期是自定值。种植箱现有存档与进度不变。
- 独立测试地图种子20261210的522格统计（不是原版地图实测，也不是玩家存档）：森林130格、河流128格、竹林127格、山脊137格；平均总资源点39.26/34.15/24.80/26.68；平均石类点5.04/9.65/1.39/9.29；竹林平均竹类植被5.92个。不同种子会变化。
- 参考：https://greenhell.fandom.com/wiki/V.1.9.1 ; https://steamdb.info/patchnotes/5970623/ ; https://www.youtube.com/watch?v=cgkQhrTjWCU ; https://greenhell.fandom.com/wiki/Plant_Cultivation ; https://wikiwiki.jp/grehell/%E8%BE%B2%E6%A5%AD ; https://greenhell.fandom.com/wiki/Abandoned_Tribal_Village/Info ; https://greenhell.fandom.com/wiki/Fishing_Dock ; https://greenhell.fandom.com/wiki/Bamboo_Camp ; https://green-hell-maps.daschi.dev/

## v0.26 生存模式出生点

原版生存模式从有限地点随机出生，剧情及亚马逊之魂有固定剧情起点；未找到官方逐难度坐标表。Steam 玩家报告低难度可能靠近废弃村庄，但不是官方确认。本文字版仅实现生存模式，故按难度设置固定候选池，每次新存档由世界种子随机选择一个。以下均为文字版候选坐标，不是原版实测出生点：

- tourist：46W26S、46W25S、45W26S、47W26S。
- walk：46W25S、45W26S、47W26S、46W27S。
- welcome：46W25S、45W27S、48W24S、44W23S、47W21S、42W25S。
- king / green_hell：48W24S、44W23S、47W21S、42W25S、49W22S、43W19S。
- custom：按危险开关、营养消耗和永久死亡设置匹配上述池。
- 不改地形生成规则、已有资源和地点；难度较低的候选池更接近废弃村庄，但不保证每格有水或全部资源。旧存档、复活检查点不重新抽签。新档仅记录真实出生格为已探索。剧情/亚马逊之魂尚未实现。
- 参考：https://wikiwiki.jp/grehell/サバイバル ; https://steamcommunity.com/app/815370/discussions/0/695374764691161503/ ; https://www.reddit.com/r/GreenHell/comments/n1zyzj/

## v0.27 生存平衡（覆盖旧规则）
- 水蛭每条每小时降低理智0.5（高难度仍乘1.5）；inspect 后 treat INDEX hand 每条耗时1游戏分钟。
- 幻影一次有效攻击即消散，无战利品，恢复5点理智；击散或逃离后冷却2游戏小时。
- 蜘蛛、蝎子毒伤3小时自然代谢，蛇毒6小时；每处毒伤每小时扣3生命。旧档未记录毒素强度时按6小时处理。上述数值为文字版设计。
- 普通行动耗时倍率0.2；移动按距离独立结算。床仍需10片棕榈叶。


## v0.28 野人回合制、箭矢与尸体（覆盖前述冲突规则）

以下数值直接取自当前 `jungle.py`，均为文字游戏平衡值。

- 遭遇野人后 `status` 显示生命、回合数、流血状态；普通行动被阻止，先 `fight` 或 `flee`。查询命令仍可使用。首次遭遇生命100，随机持有部落矛、部落弓或部落斧。
- `fight [WEAPON/fist]` 每次只推进一回合，10游戏分钟。不指定武器时选择可用武器中命中率最高者，无武器时徒手；指定 `fist` 强制徒手。攻击落空不会清除敌人。野人未被当次攻击击杀时反击一次，命中率65%，随机四肢，基础伤害10并产生流血，护甲按原判定。武器命中扣1耐久，徒手命中率35%、伤害10且不触发新的敌人流血。
- 武器命中造成独立生命伤害并开启流血，每游戏小时扣20点，不叠加。活动敌人及留在其他地图格的受伤敌人随游戏时间推进失血；活动敌人若在回合耗时内流血死亡，也会生成尸体。敌人不会主动逃跑。

| 武器代码 | 命中率 | 命中伤害 |
|---|---:|---:|
| weak_spear | 45% | 24 |
| spear | 65% | 38 |
| stone_spear | 70% | 42 |
| bone_spear | 72% | 44 |
| bamboo_spear | 55% | 30 |
| four_pronged_spear | 48% | 25 |
| tribal_spear | 78% | 48 |
| bow / bamboo_bow | 75% | 40 |
| tribal_bow | 82% | 45 |
| tribal_axe | 72% | 40 |

- `flee N/S/E/W` 向相邻地图格撤离，受地图边界限制；耗时为10分钟加跑步移动耗时。撤离时45%概率遭受基础8点反击；原地营地可能损失一件建筑，优先泥墙、木墙。野人留在原地图格并保留生命、流血、武器及箭矢状态；再次进入该格可能继续遭遇。**尚未实现跨地图格追击**。
- 死亡后原地生成野人尸体、其持有的部落武器（100耐久）和仍可回收的箭矢。`ground` 查看地面与尸体；`pickup tribal_spear ground 1` 等拾取战利品；`butcher native [BLADE]` 使用刀具采收。新鲜尸体20小时内产出2份人肉和2根骨头，过期后采收仅得2根骨头、2份蛆虫；采收增加2脏污（上限5）。
- 箭矢逐件记录耐久；射击使用耐久最高的一支并扣1，归零销毁。打中野人的箭暂存于敌人，死亡时掉到地面；射空的箭直接落地。其他射箭狩猎、捕鱼、搏斗及击落椰子的箭也可落地回收。`pickup arrow ground COUNT` 拾取，`bag` / `tool_uses` 查看耐久。旧档无独立耐久的箭按迁移逻辑初始化；不是每次回收重置耐久。
- 游戏内人肉支持 `cook human_meat`、`cook_slot human_meat`、`dry human_meat`、`start_dry human_meat` 和 `smoke human_meat`，沿用原设施及加工条件。食用生肉增加1寄生虫并扣40理智；加工后扣35理智。下表为代码数值，碳水、水分均为0。

| 食物 | 脂肪 | 蛋白质 | 精力 | 理智 | 保质期（小时） |
|---|---:|---:|---:|---:|---:|
| human_meat | 8 | 30 | 0 | -40 | 20 |
| cooked_human_meat | 10 | 40 | 15 | -35 | 48 |
| smoked_human_meat | 8 | 35 | 10 | -35 | 96 |
| dried_human_meat | 8 | 32 | 8 | -35 | 124 |

- 幻影及其他危险动物仍使用各自原有战斗逻辑，并未统一改为野人回合制。旧档没有活动野人详情时按新逻辑初始化；未追溯已经结束的历史战斗。


## v0.29 犰狳种类
v0.29：犰狳总体狩猎资源率不变，生成或捕获犰狳时大犰狳（large_armadillo）15%、小犰狳（small_armadillo）85%；两者均掉肉2、骨2，仅大犰狳掉壳1。旧存档 armadillo 尸体保留原掉落。采收使用 butcher large_armadillo 或 butcher small_armadillo。


## v0.30 建筑拆除与蓝图取消（覆盖旧拆除规则）
- `build ITEM blueprint INDEX` 放置空蓝图，不消耗材料；`build ITEM stage INDEX` 分批施工；`cancel_blueprint INDEX` 取消未完工蓝图，仅返还实际投入的材料（全部落地），释放占地，不消耗工具，基础耗时0.1小时。空蓝图不返还材料。
- `demolish INDEX BUILDING [AXE]` 用斧拆除任意已建类别，消耗一次工具耐久，基础耗时0.5小时；拆除一次即完成。每类建材分别向下取整：绳、叶、泥砖、木炭返还25%，其他材料返还60%，剩余损失。返还材料落在当前地图格的 ground，不直接进入背包。原版确认成品拆除损失部分材料，但未核实逐类固定比率；以上比例、耗时及蓝图全额返还为本作平衡设定。
- 拆前必须处理结构依赖（先拆附属件和蓝图、泥墙先于木墙、地板上的设施及梯子先于地板、树屋先拆连接桥；高处先 descend）。储物架和箱子库存原样落地，保留耐久与腐败时间。种植箱移除对应作物；围栏须无动物且拆除食水槽；有加工任务须完成并收取；火堆、石圈和烤架须灭火并清空烹饪槽与容器。拆除设施会清除相应储水、饲料、蜂群、堆肥、陷阱状态等；已产出的泥砖和整数份蜂蜜落地。旧存档按现有配方估算拆除返还，不反向修改存档。
- 查询 `sites` 获取编号，`ground` 查看掉落，`pickup ITEM ground COUNT` 回收。原版参考：https://greenhell.fandom.com/wiki/Blueprints 、https://wikiwiki.jp/grehell/%E6%97%A7%E5%BB%BA%E7%AF%89 、https://www.reddit.com/r/GreenHell/comments/17cpqfh 。
