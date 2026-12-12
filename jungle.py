#!/usr/bin/env python3
import argparse,json,random,os,math
from pathlib import Path
P=argparse.ArgumentParser(); P.add_argument('--save',default='jungle_save.json'); P.add_argument('--legacy-v037',action='store_true',default=os.environ.get('JUNGLE_LEGACY_V037')=='1'); P.add_argument('action'); P.add_argument('args',nargs='*'); a=P.parse_args(); path=Path(a.save)
FOOD={'banana':(25,0,0,0,48),'nut':(1,35,2,0,48),'coconut':(5,10,0,15,48),'mushroom':(5,0,0,0,24),'raw_meat':(0,8,30,0,12),'cooked_meat':(0,10,40,0,48),'dried_meat':(0,8,32,0,120),'fish':(0,4,20,0,12),'cooked_fish':(0,5,25,0,48),'crop':(35,0,0,0,48)}
REC={'axe':{'stick':1,'stone':1,'rope':1},'spear':{'long_stick':1,'stone':1,'rope':1},'bow':{'long_stick':1,'rope':1},'arrow':{'stick':1,'feather':2},'bandage':{'leaf':1},'tobacco_bandage':{'bandage':1,'tobacco':1},'needle':{'bone':1},'bowl':{'shell':1},'drill':{'stick':2},'armor':{'leaf':2,'stick':3,'rope':2}}
BUILD={'bed':{'leaf':5,'stick':3},'roof':{'long_stick':4,'rope':4,'leaf':6},'fire':{'stick':6},'dryer':{'long_stick':4,'rope':3},'trap':{'stick':5,'rope':2},'plot':{'stick':4,'rope':2},'collector':{'long_stick':3,'rope':2,'leaf':3},'chest':{'stick':6,'rope':2}}
BIOMES={'forest':['stick','long_stick','rope','leaf','banana','nut','mushroom','tobacco','stone','feather','tinder'],'river':['stone','stick','fish','leaf','coconut','mushroom'],'grove':['banana','coconut','nut','leaf','rope','stick'],'ridge':['stone','long_stick','stick','tobacco','feather','tinder']}
W={'stone':.5,'long_stick':1.2,'stick':.3,'raw_meat':.8,'cooked_meat':.7,'dried_meat':.4,'water':.5,'dirty_water':.5,'axe':1,'spear':1.2,'bow':.8}
FOOD.update({'blue_mushroom':(2,0,0,0,24),'soursop':(16,0,0,8,48),'honey':(25,0,0,0,120)})
REC.update({'torch':{'stick':1,'rope':1},'blowpipe':{'long_stick':1,'rope':1},'dart':{'stick':1,'frog':1}})
BUILD.update({'pen':{'long_stick':8,'rope':6},'beehive':{'stick':6,'rope':2},'trough':{'long_stick':2,'stick':4}})
for b in BIOMES.values():b.extend(['blue_mushroom','soursop','frog','hive','anthill'])
# v0.3: game-only recipes and discovery map
REC.update({'weak_spear':{'long_stick':1},'stone_blade':{'small_stone':2},'stone_spear':{'long_stick':1,'stone_blade':1,'rope':1},'bone_spear':{'long_stick':1,'bone':1,'rope':1},'bamboo_spear':{'long_bamboo':1},'bamboo_bow':{'long_bamboo':1,'rope':1},'bone_knife':{'bone':1,'rope':1},'arrow':{'small_stick':1,'feather':2},'drill':{'stick':1,'small_stick':1},'bandage':{'molineria':1}})
BUILD.update({'bed':{'palm_leaf':10},'fire':{'small_stick':6,'stick':8},'dryer':{'long_stick':7,'rope':11,'small_stick':11,'needle':3},'collector':{'long_stick':4,'stick':4,'rope':4,'banana_leaf':11},'chest':{'stick':10,'mud_brick':2,'plank':2},'plot':{'stick':4,'plank':4},'stone_ring':{'big_stone':4,'stone':8},'grill':{'long_stick':6,'rope':2},'filter':{'long_stick':2,'bamboo_log':1,'rope':2,'charcoal':3,'stone':2},'fish_trap':{'stick':27},'cage_trap':{'small_stick':6,'stick':16,'rope':4},'killer_trap':{'log':4,'long_stick':1,'rope':7,'stick':1,'small_stick':4},'snare':{'log':2,'long_stick':1,'rope':8,'stick':2},'log_bed':{'log':3,'long_stick':2,'rope':4,'palm_leaf':8},'smoker':{'long_bamboo':4,'bamboo_stick':14,'rope':6,'banana_leaf':5},'bamboo_shelter':{'long_bamboo':8,'rope':6,'palm_leaf':8},'weapon_rack':{'long_stick':7,'rope':4},'prawn_trap':{'bamboo_log':1,'rope':2},'rod_trap':{'log':2,'long_stick':1,'rope':4,'small_stick':2,'fish_hook':1},'mud_mixer':{'log':4,'stick':8},'large_plot':{'stick':4,'log':4}})
POI={(46,26):('废弃部落营地',['dryer','bamboo_dryer','stone_ring','cage_trap','campfire']),(51,27):('制毒工厂',['collector','bamboo_collector','grill']),(51,28):('工厂外围',['killer_trap']),(51,19):('钓鱼码头',['filter','bamboo_filter','fish_trap','large_fish_trap']),(40,24):('坠机洞穴',['log_bed']),(40,19):('电梯洞穴',['snare']),(53,16):('废弃营地',['smoker','wood_smoker']),(52,17):('竹林营地',['stone_ring']),(52,16):('蝎子洞穴',['bamboo_shelter']),(47,17):('西部营地',['weapon_rack','bamboo_weapon_rack']),(35,25):('水蟒岛',['prawn_trap','rod_trap','campfire'])}
LOCATION_BLUEPRINTS={b for _,bs in POI.values() for b in bs}
MUD_BLUEPRINTS={'mud_mixer','mud_wall','mud_shower','charcoal_furnace','parrot_nest'}
for b in BIOMES.values():b.extend(['small_stick','small_stone','big_stone','palm_leaf','banana_leaf','molineria','log','plank','feather'])
BIOMES['grove'].extend(['long_bamboo','bamboo_stick','bamboo_log']);BIOMES['river'].extend(['mud']);BIOMES['ridge'].extend(['charcoal','obsidian'])
REC.update({'mud_brick':{'mud':2,'charcoal':1},'fish_hook':{'bone':1},'plank':{'log':1}})
W.update({'log':4,'big_stone':2,'small_stone':.15,'small_stick':.1,'plank':1,'long_bamboo':1,'bamboo_log':3,'mud':2,'mud_brick':2,'palm_leaf':.4,'banana_leaf':.4})
FOOD.update({'brazil_nut':(1,35,2,0,72),'orange_fruit':(15,0,0,5,48),'yellow_mushroom':(5,0,0,0,24),'canned_food':(20,15,25,0,720),'capybara_meat':(0,10,35,0,12),'tapir_meat':(0,12,40,0,12),'peccary_meat':(0,8,30,0,12)})
BIOMES['forest'].extend(['brazil_nut','orange_fruit','yellow_mushroom'])
WEAPONS={'weak_spear':(.45,25),'spear':(.65,50),'stone_spear':(.70,60),'bone_spear':(.72,65),'bamboo_spear':(.55,35),'bow':(.75,60),'bamboo_bow':(.75,55)}
# v0.4 building simulation
BUILD.update({'mud_mixer':{'stick':4,'log':8},'log_bed':{'log':4,'stick':8,'long_stick':6,'palm_leaf':8},'pen':{'long_stick':13,'rope':13,'stick':5},'beehive':{'long_stick':4,'rope':2,'stick':16,'mud_brick':2},'water_trough':{'stick':4,'long_stick':2,'mud_brick':2},'mud_filter':{'long_stick':8,'mud_brick':5,'charcoal':6,'small_stone':8,'big_stone':3,'bamboo_stick':1},'mud_shower':{'log':4,'long_stick':6,'rope':4,'mud_brick':8,'bamboo_stick':1},'charcoal_furnace':{'mud_brick':3},'forge':{'long_stick':5,'mud_brick':6},'wall':{'long_stick':9},'mud_wall':{'mud_brick':8},'frame':{'log':4,'long_stick':4,'rope':4},'roof':{'palm_leaf':16},'stand_stick':{'long_stick':3,'rope':3},'stand_log':{'long_stick':6,'rope':4},'stand_stone':{'stick':12,'rope':4}})
REC.pop('mud_brick',None)
BIOMES['ridge'].append('iron_ore')
TRAPS={'trap','cage_trap','killer_trap','snare','fish_trap','rod_trap','prawn_trap'}
RACKS={'stand_stick':({'stick','small_stick'},40),'stand_log':({'log'},10),'stand_stone':({'stone','small_stone'},40),'weapon_rack':(set(WEAPONS)|{'axe','stone_blade','bone_knife'},4)}
FUNCTIONS={ 'bed':'安全睡眠','log_bed':'安全睡眠','roof':'遮雨','bamboo_shelter':'遮雨及睡眠','fire':'烹饪烧水','stone_ring':'扩展火堆','grill':'烹饪多份','dryer':'定时晾肉','smoker':'燃火熏肉','collector':'持续集水','filter':'过滤水','mud_filter':'过滤并储水','mud_shower':'雨水洗澡','mud_mixer':'制泥砖','charcoal_furnace':'制木炭','forge':'冶炼','plot':'种植','large_plot':'种植','pen':'养殖','trough':'储饲料','water_trough':'储饮水','beehive':'产蜜','chest':'储物','frame':'建筑支撑','wall':'营地防御','mud_wall':'强化防御',**{k:'定时捕获' for k in TRAPS},**{k:'分类储存' for k in RACKS}}
# v0.5 husbandry
FEED={'small_leaf_pile':10,'banana':10,'nut':5,'honey':12.5,'soursop':12.5,'monstera_fruit':25,'cassava':100/3,'water_lily':5,'brazil_nut':10,'coconut':10,'mushroom':5,'blue_mushroom':5,'yellow_mushroom':5,'orange_fruit':10,'crop':10,'heart_of_palm':10,'malanga':10}
GEST={'capybara':72,'peccary':72,'tapir':96}
BUILD['trough']={'stick':6,'rope':4,'plank':4}
BIOMES['forest'].extend(['monstera_fruit','cassava','heart_of_palm','malanga']);BIOMES['river'].append('water_lily')
for k in ('monstera_fruit','cassava','heart_of_palm','malanga','water_lily'):FOOD.setdefault(k,(15,0,0,0,48))
# v0.6 cultivation: seed, box, output, yield, first growth hours, repeat hours
CROPS={
 'banana':('banana_seed','large_plot','banana',5,72,48),
 'nut':('nut','large_plot','nut',2,96,48),
 'orange_fruit':('orange_seed','plot','orange_fruit',3,48,24),
 'soursop':('soursop_seed','large_plot','soursop',2,84,48),
 'monstera':('monstera_flower_dried','large_plot','monstera_fruit',1,96,60),
 'cassava':('cassava_root','large_plot','cassava',1,60,0),
 'malanga':('malanga','plot','malanga',1,48,0),
 'molineria':('molineria_flower_dried','plot','molineria',3,60,0),
 'tobacco':('tobacco_flower_dried','plot','tobacco',3,72,0),
 'lily':('lily_flower_dried','plot','lily_leaf',3,60,0),
 'herb':('herb_flower_dried','plot','herb_leaf',3,48,0),
 'psychotria':('psychotria_berry_dried','plot','psychotria_berry',3,72,0),
 'quassia':('quassia_flower_dried','large_plot','quassia_flower',2,96,0),
 'brazil_tree':('brazil_nut','large_plot','long_stick',2,120,0),
 'bamboo':('bamboo_stick','large_plot','long_bamboo',2,96,0)}
# Plots saved before cycle targets were recorded finish their current cycle at the old rate.
LEGACY_CROP_HOURS={
 'banana':(72, 36),
 'nut':(72, 36),
 'soursop':(72, 36),
 'monstera':(72, 48),
 'cassava':(48, 0),
 'molineria':(48, 0),
 'tobacco':(48, 0),
 'lily':(48, 0),
 'psychotria':(48, 0),
 'quassia':(72, 0),
 'brazil_tree':(96, 0),
 'bamboo':(72, 0),
}
SEEDS={'banana':('banana_seed',1),'orange_fruit':('orange_seed',1),'soursop':('soursop_seed',1),'cassava':('cassava_root',2),'molineria':('molineria_flower',1),'tobacco':('tobacco_flower',1),'lily_leaf':('lily_flower',1),'herb_leaf':('herb_flower',1)}
DRY_SEEDS={k[0][:-6]:k[0] for k in CROPS.values() if k[0].endswith('_dried')}
FERT={'animal_dung':10,'spoiled':8,'spoiled_banana':12,'spoiled_cassava':60,'spoiled_malanga':46,'spoiled_blue_mushroom':8,'spoiled_mushroom':8,'spoiled_yellow_mushroom':4,'spoiled_nut':6,'spoiled_brazil_nut':4,'spoiled_orange_fruit':6,'spoiled_soursop':8,'compost':50}
BIOMES['forest'].extend(['monstera_flower','lily_leaf','herb_leaf','psychotria_berry','quassia_flower'])
BUILD['composter']={'stick':12,'rope':4,'plank':4};FUNCTIONS['composter']='有机物堆肥'
COMPOST={'spoiled_meat'}|set(FERT)|set(FOOD)|{'palm_leaf','banana_leaf','small_leaf_pile','bone','feather','tinder'}
# v0.7: resource processing and local construction plots
HARVEST={'log':{'stick':4,'plank':1},'long_stick':{'stick':2},'stick':{'small_stick':2},'long_bamboo':{'bamboo_stick':2},'big_stone':{'stone':3},'bone':{'needle':2},'charcoal':{'ash':1},'mud_brick':{'empty_mold':3},'palm_leaf':{'small_leaf_pile':1},'banana_leaf':{'small_leaf_pile':1},'green_coconut':{'coconut':1},'coconut':{'shell':2,'coconut_flesh':2},'brazil_nut':{'nut':1,'brazil_nut_shell':1},'brazil_nut_shell':{},'dry_leaf_bundle':{'tinder':1},'herb_leaf':{'fiber':1}}
HARVEST.pop('brazil_nut_shell')
HARVEST.update({'fish':{'fish_fillet':1,'fish_bone':2},'spoiled_meat':{'maggots':2},'dead_bird':{'raw_meat':1,'feather':3}})
FOOD['fish_fillet']=(0,4,20,0,12)
CARCASSES={'capybara':{'capybara_meat':4,'bone':5},'peccary':{'peccary_meat':3,'bone':4},'tapir':{'tapir_meat':6,'bone':4},'armadillo':{'raw_meat':2,'bone':2,'armadillo_shell':1},'large_armadillo':{'raw_meat':2,'bone':2,'armadillo_shell':1},'small_armadillo':{'raw_meat':2,'bone':2},'jaguar':{'raw_meat':3,'bone':3},'anteater':{'raw_meat':2,'bone':2}}
CHOP={'log':{'long_stick':2,'plank':1},'long_stick':{'stick':2},'stick':{'small_stick':2},'long_bamboo':{'bamboo_stick':2},'green_coconut':{'coconut':1}}
VEGETATION={'small_tree':{'long_stick':2,'stick':2},'tree':{'log':2,'long_stick':2,'stick':2},'palm':{'palm_leaf':5,'tinder':1},'banana_tree':{'banana_leaf':4,'banana':2,'fiber':1},'bamboo_cluster':{'long_bamboo':4,'bamboo_stick':2},'bamboo_tree':{'bamboo_log':2,'long_bamboo':2},'bush':{'small_leaf_pile':3},'rock':{'big_stone':1,'stone':2}}
for b in BIOMES.values():
 for k in ('log','plank','long_stick','long_bamboo','bamboo_log','mud','palm_leaf','banana_leaf'):
  while k in b:b.remove(k)
 b.extend(['dry_leaf_bundle','bird_nest','wood_resin','green_coconut'])
REC.pop('plank',None)
REC.update({'stone_axe':{'stick':1,'stone':2,'rope':1},'bone_axe':{'stick':1,'bone':2,'rope':1},'obsidian_axe':{'stick':1,'obsidian':1,'rope':1},'coconut_bidon':{'green_coconut':1,'rope':1}})
BUILD.update({'floating_frame':{'bamboo_log':3,'long_bamboo':3,'rope':9},'tri_floating_frame':{'bamboo_log':3,'long_bamboo':1,'rope':2},'treehouse_frame':{'log':12,'long_stick':24,'rope':12},'bamboo_treehouse_frame':{'bamboo_log':12,'long_bamboo':24,'rope':12},'tree_platform':{'log':4,'long_stick':8,'stick':4,'rope':8},'bamboo_tree_platform':{'bamboo_log':4,'long_bamboo':8,'bamboo_stick':4,'rope':9},'climbing_rope':{'rope':3},'footbridge':{'long_stick':6,'rope':4},'floor':{'long_stick':9},'ladder':{'long_stick':2,'stick':6,'rope':4}})
FLOAT={'floating_frame','tri_floating_frame'};TREE={'treehouse_frame','bamboo_treehouse_frame','tree_platform','bamboo_tree_platform'};WATERBUILD={'fish_trap','rod_trap','prawn_trap'};SUPPORT=FLOAT|TREE|{'frame'};ATTACH={'wall','mud_wall','roof','floor','ladder','climbing_rope','footbridge'}
FUNCTIONS.update({k:'水面建筑基础' for k in FLOAT});FUNCTIONS.update({k:'树上建筑基础' for k in TREE});FUNCTIONS.update({'climbing_rope':'攀爬树屋','footbridge':'连接两个树上平台','floor':'上层支撑','ladder':'楼层通行'})
FOOD['coconut_flesh']=(3,5,0,0,48)
W.update({'fiber':.2,'bird_nest':.2,'dry_leaf_bundle':.2,'green_coconut':1.0,'empty_mold':.5,'small_leaf_pile':.1})
AXES={'axe','stone_axe','bone_axe','obsidian_axe'};TINDER={'tinder','dry_leaf_bundle','bird_nest','fiber'}
# v0.8 inventory and storage
HEAVY={'log':3,'bamboo_log':3,'long_stick':5,'long_bamboo':5,'palm_leaf':5,'banana_leaf':5,'big_stone':1,'green_coconut':1,'mud_brick':1,'mud':1}
W.update({'log':5,'bamboo_log':5,'long_stick':1.5,'long_bamboo':1.2,'palm_leaf':.6,'banana_leaf':.6,'big_stone':3,'green_coconut':1.5,'mud_brick':3,'stick':.5,'small_stick':.2,'bamboo_stick':.4,'plank':.7,'rope':.4,'stone':1,'small_stone':1,'obsidian':1.2,'resin':.1,'bird_nest':.2,'tinder':.2,'fiber':.2,'small_leaf_pile':.2,'dry_leaf_bundle':.2,'charcoal':.4,'ash':.2,'iron_ore':1.4,'melted_iron':1,'brazil_nut':.3,'brazil_nut_shell':.2,'coconut':3.15,'bone':1.2,'bow':3,'bamboo_bow':2.5,'arrow':.3,'drill':.7,'torch':1.4,'banana':.5,'capybara_meat':2.5,'tapir_meat':2.8})
# Unverified weights are explicit estimates, not wiki facts.
VERIFIED_WEIGHT=set(W)-{'mud','water','dirty_water','axe','spear','raw_meat','cooked_meat','dried_meat'}
W.update({'axe':2,'spear':4,'weak_spear':3,'stone_spear':4,'bone_spear':4,'bamboo_spear':2.1,'stone_blade':.5,'bone_knife':.8,'blowpipe':2,'dart':.1,'armor':1.5,'raw_meat':2,'cooked_meat':1.5,'dried_meat':1,'peccary_meat':2,'fish':.8,'fish_fillet':.5,'cooked_fish':.5,'nut':.1,'mushroom':.2,'blue_mushroom':.2,'yellow_mushroom':.2,'soursop':.5,'cassava':.6,'malanga':.5,'monstera_fruit':.5,'orange_fruit':.2,'honey':.2,'coconut_flesh':.3,'shell':.4,'bowl':.4,'feather':.05,'needle':.1,'fish_bone':.05,'bandage':.1,'tobacco_bandage':.1,'canned_food':.5})
W.update({'stone_axe':1.5,'wood_resin':.1});VERIFIED_WEIGHT.update({'stone_axe','wood_resin','bamboo_spear','coconut_flesh','mushroom'})
TOOLS=set(WEAPONS)|{'axe','stone_axe','bone_axe','obsidian_axe','blowpipe','fishing_rod','bamboo_fishing_rod','torch'}
BLADES={'stone_blade','bone_knife'}; FIRETOOLS={'drill','plank','fire_bow','tribal_firestarter'}
PICKS={'stone_pickaxe','metal_pickaxe'}
REC.update({'stone_pickaxe':{'stick':1,'stone_blade':1,'rope':1},'stone_axe':{'small_stone':1,'stick':1},'four_pronged_spear':{'long_stick':1,'small_stick':2,'rope':1}})
WEAPONS['four_pronged_spear']=(.48,35)
TOOLS.update(PICKS|{'four_pronged_spear'})
WEAPONS.update({'tribal_spear':(.78,100),'tribal_bow':(.82,100),'tribal_axe':(.72,100)})
TOOLS.update({'tribal_spear','tribal_bow','tribal_axe'});AXES.add('tribal_axe')
BOWS={'bow','bamboo_bow','tribal_bow'}
BOW_MIN_ENERGY=25
DURABLE=TOOLS|BLADES|(FIRETOOLS-{'plank'})|{'armor'}
ARMORS={'armor':.45,'leaf_armor':.25,'stick_armor':.45,'bamboo_armor':.55,'bone_armor':.7,'armadillo_armor':.85,'metal_armor':.95}
LIMBS=('left_arm','right_arm','left_leg','right_leg')
REC.update({'leaf_armor':{'banana_leaf':1,'rope':2},'stick_armor':{'banana_leaf':1,'stick':3,'rope':2},'bamboo_armor':{'banana_leaf':1,'bamboo_stick':3,'rope':2},'bone_armor':{'banana_leaf':1,'bone':3,'rope':2},'armadillo_armor':{'banana_leaf':1,'armadillo_shell':1,'rope':2},'metal_armor':{'banana_leaf':1,'metal_armor_cast':3,'rope':2},'metal_armor_cast':{'melted_iron':1,'empty_mold':1,'stick':1}})
DURABLE.update(ARMORS)
DURABLE.add('arrow')
W.update({'leaf_armor':1.2,'stick_armor':2.2,'bamboo_armor':2.0,'bone_armor':3.0,'armadillo_armor':3.2,'metal_armor':4.0,'unsafe_water':.5})
VERIFIED_WEIGHT.update(('leaf_armor','armadillo_armor'))
WATERS=('water','unsafe_water','dirty_water')
W.update({'tribal_spear':3.5,'tribal_bow':3,'tribal_axe':4})
W.update({'stone_pickaxe':2.6,'metal_pickaxe':2.6,'four_pronged_spear':3.0})
TOOL_USES={'刀具':'小树、灌木、叶片、椰子、动物采收、劈木','斧头':'树木、竹子、劈木、椰子、拆建筑','镐':'铁矿、低效率砍树','长矛及弓':'狩猎、防身、捕鱼、打椰子','小石头':'投掷打椰子','取火器':'点燃引火物','骨针及鱼骨':'皮下虫'}

RACKS.update({'stand_stick':({'stick','bamboo_stick'},40),'stand_small_stick':({'small_stick'},50),'stand_log':({'log','bamboo_log'},20),'stand_long':({'long_stick','long_bamboo'},20),'stand_rope':({'rope'},30),'stand_leaf':({'palm_leaf','banana_leaf'},60),'stand_stone':({'stone','small_stone','bone','plank','charcoal','obsidian','iron_ore'},40),'stand_big':({'big_stone','green_coconut','mud_brick'},20),'weapon_rack':(TOOLS|BLADES,9),'shelf':(set(),9),'hanging_shelf':(set(),9)})
BUILD.update({'stand_small_stick':{'stick':4,'rope':2},'stand_long':{'long_stick':4,'rope':2},'stand_rope':{'long_stick':4,'rope':4},'stand_leaf':{'long_stick':3,'rope':2},'stand_big':{'stick':18,'rope':6},'shelf':{'long_stick':10,'plank':3,'stick':6,'rope':6},'hanging_shelf':{'stick':6,'rope':4,'plank':2}})
FUNCTIONS.update({k:'独立分类收纳' for k in RACKS})
BUILD.update({
 'parrot_nest':{'mud_brick':4,'stick':2},
 'bamboo_frame':{'bamboo_log':4,'long_bamboo':4,'rope':4},'tri_frame':{'log':3,'long_stick':3,'rope':3},
 'balcony':{'long_stick':4,'rope':2},'shed':{'log':2,'long_stick':5,'rope':5},
 'hut':{'stick':8,'long_stick':3,'palm_leaf':13,'rope':1},
 'small_shelter':{'stick':2,'long_stick':2,'palm_leaf':6,'rope':1},
 'bamboo_wall':{'long_bamboo':9},'half_wall':{'long_stick':5},'window_wall':{'long_stick':6},
 'doorway':{'long_stick':7},'side_doorway':{'long_stick':7},'door':{'stick':9,'rope':2},
 'mud_roof':{'mud_brick':7},'notched_roof':{'mud_brick':5},'banana_roof':{'banana_leaf':16},
 'mud_window_wall':{'mud_brick':5},'mud_shed_wall':{'mud_brick':4},'fireside_wall':{'mud_brick':8},
 'bamboo_ladder':{'long_bamboo':2,'bamboo_stick':6,'rope':4},
 'banana_bed':{'banana_leaf':10},'bamboo_bed':{'bamboo_log':4,'bamboo_stick':4,'long_bamboo':6,'palm_leaf':8},
 'campfire':{'small_stick':8,'stick':13,'big_stone':4,'stone':8},
 'pottery_table':{'stick':10,'plank':7,'long_stick':4,'rope':4,'bamboo_log':1,'bowl':1},
 'large_fish_trap':{'stick':50},'bow_trap':{'long_stick':4,'rope':5,'stick':2,'small_stick':1},
 'spike_trap':{'stick':12,'small_leaf_pile':1},'frog_stretcher':{'stick':4,'rope':1},
 'insect_trough':{'mud_brick':1},'basket_small':{'rope':2,'palm_leaf':4},
 'basket_large':{'rope':4,'palm_leaf':8},'armor_stand':{'log':1,'stick':2,'rope':1},
 'arrow_holder':{'bamboo_log':1,'rope':1},'sled':{'long_stick':4,'stick':4,'rope':6},
 'cargo_elevator':{'log':4,'long_stick':4,'rope':8},
 'fence':{'stick':6,'rope':2},'palisade':{'log':4,'rope':3},'gate':{'long_stick':5,'rope':3},
 'lookout':{'long_stick':6,'log':2,'rope':4},
 'workbench':{'log':2,'plank':2,'rope':2},
 'torch_stand':{'log':1,'rope':2},'torch_holder':{'plank':1,'rope':1},
 'table':{'log':2,'plank':2},'chair':{'stick':4,'plank':1},
 'bench':{'log':1,'plank':2},'nightstand':{'plank':2,'stick':2},'drums':{'log':2,'rope':2},
 'trophy_board':{'plank':2,'rope':1},'painting':{'plank':1,'charcoal':2,'rope':1},
 'leaf_decoration':{'palm_leaf':2,'rope':1},'rope_decoration':{'rope':2},'bone_decoration':{'bone':2,'rope':1},
})
ROOFS={'roof','mud_roof','notched_roof','banana_roof'}
COVER_STRUCTURES=ROOFS|{'bamboo_shelter','hut','small_shelter'}
BEDS={'bed','log_bed','banana_bed','bamboo_bed','bamboo_shelter','hut','small_shelter'}
FIRES={'fire','campfire','stone_ring','fireside_wall'}
DEFENSE={'palisade','gate','fence'}
DECOR={'table','chair','bench','nightstand','drums','trophy_board','painting','leaf_decoration','rope_decoration','bone_decoration'}
SUPPORT.update({'bamboo_frame','tri_frame','shed','lookout'})
ATTACH.update(ROOFS|{'balcony','bamboo_wall','half_wall','window_wall','doorway','side_doorway','door','mud_window_wall','mud_shed_wall','fireside_wall','bamboo_ladder','cargo_elevator','torch_holder','painting','trophy_board','leaf_decoration','rope_decoration','bone_decoration'})
TRAPS.update({'large_fish_trap','bow_trap','spike_trap'})
WATERBUILD.add('large_fish_trap')
MUD_BLUEPRINTS.update({'mud_roof','notched_roof','mud_window_wall','mud_shed_wall','fireside_wall','pottery_table'})
MUD_BLUEPRINTS.remove('parrot_nest')
RACKS.update({'cargo_elevator':({'log','bamboo_log','long_stick','long_bamboo','mud_brick'},12),'arrow_holder':({'arrow'},30),'armor_stand':(set(ARMORS),4),'sled':({'log','bamboo_log','long_stick','long_bamboo','mud_brick'},12),'basket_small':(set(),12),'basket_large':(set(),24),'table':(set(),6),'nightstand':(set(),3)})
FUNCTIONS.update({b:'营地防御工事' for b in DEFENSE})
FUNCTIONS.update({b:'营地家具或装饰' for b in DECOR})
FUNCTIONS.update({b:'结构部件' for b in SUPPORT|ATTACH if b not in FUNCTIONS})
FUNCTIONS.update({b:'储存物资' for b in RACKS if b not in FUNCTIONS})
FUNCTIONS['parrot_nest']='吸引鹦鹉，收集羽毛和鸟蛋'
PARROT_SETTLE_HOURS=72
PARROT_NEST_HOURS=24
FACILITY_VARIANTS={'bamboo_dryer':'dryer','wood_smoker':'smoker','bamboo_collector':'collector','bamboo_filter':'filter'}
VARIANT_RECIPES={
 'bamboo_dryer':{'long_bamboo':3,'bamboo_stick':14,'rope':7},
 'wood_smoker':{'long_stick':3,'small_stick':6,'rope':3,'banana_leaf':3},
 'bamboo_collector':{'long_bamboo':4,'bamboo_stick':4,'rope':4,'banana_leaf':11},
 'bamboo_filter':{'long_bamboo':2,'bamboo_log':1,'rope':2,'charcoal':3,'stone':2},
 'bamboo_weapon_rack':{'long_bamboo':7,'rope':4},
 'stand_bamboo_log':{'long_bamboo':6,'rope':4},
 'stand_bamboo_stick':{'long_bamboo':2,'bamboo_stick':2,'rope':3},
 'stand_long_bamboo':{'long_bamboo':4,'rope':2},
 'stand_banana_leaf':{'long_stick':3,'rope':2},
 'stand_palm_leaf':{'long_stick':3,'rope':2},
 'bamboo_tri_frame':{'bamboo_log':3,'long_bamboo':3,'rope':3},
 'bamboo_balcony':{'long_bamboo':4,'rope':2},
 'bamboo_shed':{'bamboo_log':2,'long_bamboo':5,'rope':5},
 'bamboo_half_wall':{'long_bamboo':5},'bamboo_window_wall':{'long_bamboo':6},
 'bamboo_doorway':{'long_bamboo':7},'bamboo_side_doorway':{'long_bamboo':7},
 'bamboo_door':{'bamboo_stick':9,'rope':2},'bamboo_floor':{'long_bamboo':9},
 'mud_half_wall':{'mud_brick':4},'mud_doorway':{'mud_brick':4},'mud_side_doorway':{'mud_brick':4},
 'bamboo_armor_stand':{'bamboo_log':1,'bamboo_stick':2,'rope':2},
 'bamboo_shelf':{'bamboo_log':2,'long_bamboo':4,'bamboo_stick':6,'rope':6},
 'bamboo_hanging_shelf':{'bamboo_log':1,'rope':1},
 'bamboo_fence':{'bamboo_stick':6,'rope':2},
 'bamboo_palisade':{'bamboo_log':4,'rope':3},'bamboo_gate':{'long_bamboo':5,'rope':3},
}
LEAF_DECOR={
 'leaf_screen':{'palm_leaf':2,'log':1},'leaf_chain':{'palm_leaf':1,'stick':1},
 'leaf_curtain':{'palm_leaf':1,'stick':1},'leaf_net':{'palm_leaf':1,'feather':2,'stick':1},
 'leaf_feather_hanging':{'palm_leaf':1,'feather':3,'stick':1},
}
ROPE_DECOR={
 'bamboo_chime':{'bamboo_stick':2,'rope':1},'feather_hanging':{'feather':10,'rope':1},
 'feather_curtain':{'feather':10,'rope':1},'medium_feather_hanging':{'feather':5,'rope':1},
 'small_feather_hanging':{'feather':2,'rope':1},'rope_net':{'stick':1,'rope':1},
 'rope_curtain':{'stick':1,'rope':4},'large_rope_net':{'stick':1,'rope':2},'rope_screen':{'rope':4,'stick':2},
}
BONE_DECOR={
 'bone_pendant':{'feather':3,'bone':2,'rope':1},'skull_curtain':{'stick':1,'skull':3,'rope':1},
 'bone_curtain':{'stick':1,'bone':4,'skull':2,'rope':1},'hanging_skull':{'skull':1,'rope':1},
 'skull_totem':{'log':1,'rope':2,'feather':2,'skull':3},'bone_totem':{'log':1,'rope':2,'feather':2,'bone':2},
}
PAINTINGS={
 'painting_muagi':{'log':1,'charcoal':2,'rope':1},
 'painting_yabahuaca':{'log':1,'blue_mushroom':2,'psychotria_berry':1,'yellow_mushroom':1,'small_leaf_pile':1},
 'painting_waraha':{'log':1,'yellow_mushroom':2,'maggots':2,'charcoal':4},
 'painting_capybara':{'log':1,'small_leaf_pile':2,'charcoal':1,'yellow_mushroom':1},
 'painting_caiman':{'log':1,'mushroom':2,'maggots':3,'charcoal':1},
 'painting_anaconda':{'log':1,'charcoal':2},'painting_ungaraca':{'log':1,'charcoal':2},
 'painting_mia':{'log':1,'charcoal':2},
 'painting_piranha':{'log':1,'blue_mushroom':2,'psychotria_berry':2,'yellow_mushroom':1},
 'painting_armadillo':{'log':1,'blue_mushroom':2,'small_leaf_pile':1},
 'painting_spider':{'log':1,'charcoal':2},'painting_scorpion':{'log':1,'charcoal':2},
}
BUILD.update(VARIANT_RECIPES|LEAF_DECOR|ROPE_DECOR|BONE_DECOR|PAINTINGS)
NEW_DECOR=LEAF_DECOR.keys()|ROPE_DECOR.keys()|BONE_DECOR.keys()|PAINTINGS.keys()
FREESTANDING_DECOR={'leaf_screen','skull_totem','bone_totem'}
WALL_DECOR=(NEW_DECOR-FREESTANDING_DECOR-{'hanging_skull'})|{'painting','trophy_board','leaf_decoration','rope_decoration','bone_decoration'}
DECOR.update(NEW_DECOR)
DOORWAYS={'doorway','side_doorway','bamboo_doorway','bamboo_side_doorway','mud_doorway','mud_side_doorway'}
DOORS={'door','bamboo_door'}
FLOORS={'floor','bamboo_floor','notched_roof'}
GATES={'gate','bamboo_gate'}
SUPPORT.update({'bamboo_tri_frame','bamboo_shed'})
ATTACH.update(WALL_DECOR|DOORWAYS|DOORS|FLOORS|{'hanging_skull','bamboo_balcony','bamboo_half_wall','bamboo_window_wall','mud_half_wall'})
DEFENSE.update({'bamboo_fence','bamboo_palisade','bamboo_gate'})
MUD_BLUEPRINTS.update({'mud_half_wall','mud_doorway','mud_side_doorway'})
RACKS.update({
 'bamboo_weapon_rack':RACKS['weapon_rack'],'bamboo_armor_stand':RACKS['armor_stand'],
 'bamboo_shelf':RACKS['shelf'],'bamboo_hanging_shelf':RACKS['hanging_shelf'],
 'stand_bamboo_log':({'bamboo_log'},20),'stand_bamboo_stick':({'bamboo_stick'},40),'stand_long_bamboo':({'long_bamboo'},20),
 'stand_banana_leaf':({'banana_leaf'},30),'stand_palm_leaf':({'palm_leaf'},30),'trophy_board':({'skull','jaguar_trophy','peccary_trophy'},1),
})
FUNCTIONS.update({b:FUNCTIONS[base] for b,base in FACILITY_VARIANTS.items()})
FUNCTIONS.update({b:'分类储存' for b in RACKS if b not in FUNCTIONS})
FUNCTIONS.update({b:'营地装饰' for b in NEW_DECOR})
FUNCTIONS.update({b:'结构部件' for b in SUPPORT|ATTACH if b not in FUNCTIONS})
FUNCTIONS.update({b:'营地防御工事' for b in DEFENSE})
# Events represent successful collection, crafting, and building, not merely seeing materials.
ITEM_BLUEPRINTS={
 'plank':('plot','large_plot'),
 'feather':('parrot_nest',),
 'bamboo_log':('stand_bamboo_log',),'bamboo_stick':('stand_bamboo_stick',),'long_bamboo':('stand_long_bamboo',),
 **{spec[0]:('plot','large_plot') for spec in CROPS.values()},
 'blowpipe':('pen',),
 'queen_bee':('beehive',),
 'honey':('beehive',),
 'rope':('stand_rope',),
 'palm_leaf':('stand_leaf','stand_palm_leaf'),
 'banana_leaf':('stand_leaf','stand_banana_leaf'),
 'small_stone':('stand_stone',),
 'big_stone':('stand_big',),
 'iron_ore':('forge',),
 'mud_brick':('forge',),
}
BLUEPRINT_HINTS={
 **{b:'在河岸执行 take_mud' for b in sorted(MUD_BLUEPRINTS)},
 'parrot_nest':'取得一根羽毛','workbench':'完成一面墙','insect_trough':'完成动物围栏',
 'campfire':'前往旧村或水蟒岛，或建成石圈',
 **{b:'建成装饰工作台' for b in sorted(DECOR|{'torch_stand','torch_holder'})},
 'plot':'取得木板或可播种材料','large_plot':'取得木板或可播种材料',
 'stand_bamboo_log':'取得竹原木','stand_bamboo_stick':'取得竹棍','stand_long_bamboo':'取得长竹竿','stand_palm_leaf':'取得棕榈叶','stand_banana_leaf':'取得香蕉叶',
 'stand_rope':'取得绳索','stand_leaf':'取得棕榈叶或香蕉叶',
 'stand_stone':'取得小石头','stand_big':'取得大石头',
 'forge':'取得铁矿或泥砖','pen':'制作吹箭筒，或用套索捕获猎物',
 'trough':'建成动物围栏','water_trough':'建成动物围栏',
 'beehive':'取得蜂王或蜂蜜',
 'mud_filter':'取得河泥并解锁集水器和净水器',
}
for blueprint in sorted(LOCATION_BLUEPRINTS):
 visits=[f'{label}（{x}W、{y}S）' for (x,y),(label,items) in POI.items() if blueprint in items]
 BLUEPRINT_HINTS[blueprint]='前往'+'或'.join(visits)
STARTER_BLUEPRINTS=BUILD.keys()-BLUEPRINT_HINTS.keys()

def learn_blueprints(names):
 known=set(s.get('unlocked',[]))
 new=set(names)-known
 known.update(new)
 if {'mud_mixer','collector','filter'}<=known and 'mud_filter' not in known:
  known.add('mud_filter');new.add('mud_filter')
 if new:
  s['unlocked']=sorted(known)
  print('解锁蓝图:',', '.join(sorted(new)))

def initialize_blueprints():
 if s.get('material_variants_initialized'):return
 if s.get('buildings_expanded'):
  known=set(s['unlocked'])|STARTER_BLUEPRINTS
  known.update(b for (x,y),(_,items) in POI.items() if f'{x},{y}' in s['seen'] for b in items)
  if 'mud_mixer' in known:known.update(MUD_BLUEPRINTS)
  if any(c.get('workbench') for c in s['camps'].values()):known.update(DECOR|{'torch_stand','torch_holder'})
  for item in ('bamboo_log','bamboo_stick','long_bamboo','palm_leaf','banana_leaf'):
   if has(item):known.update(ITEM_BLUEPRINTS[item])
  s['unlocked']=sorted(known);s['material_variants_initialized']=True
  return
 if s.get('blueprints_initialized'):
  known=set(s['unlocked'])|STARTER_BLUEPRINTS
  if has('feather'):known.add('parrot_nest')
  if 'mud_mixer' in known:known.update(MUD_BLUEPRINTS)
  if any(c.get('wall') for c in s['camps'].values()):known.add('workbench')
  if any(c.get('pen') for c in s['camps'].values()):known.add('insect_trough')
  if any(c.get('stone_ring') for c in s['camps'].values()):known.add('campfire')
  if 'fish_trap' in known:known.add('large_fish_trap')
  s['unlocked']=sorted(known);s['buildings_expanded']=True
  return
 # Existing saves keep the blueprints their version already let them build.
 known=set(s.get('unlocked',[]))
 known.update(b for (x,y),(_,items) in POI.items() if f'{x},{y}' in s['seen'] for b in items)
 known.update(STARTER_BLUEPRINTS | (BUILD.keys()-BLUEPRINT_HINTS.keys()))
 known.update({'plot','large_plot','pen','beehive','trough','water_trough','forge','stand_rope','stand_leaf','stand_stone','stand_big','mud_wall','mud_shower','charcoal_furnace'})
 if has('feather'):known.add('parrot_nest')
 if s.get('mud_discovered') or has('mud') or any(c.get('mud_mixer') for c in s['camps'].values()):
  known.update(MUD_BLUEPRINTS)
 if {'collector','filter'}<=known:known.add('mud_filter')
 s['unlocked']=sorted(known)
 s['blueprints_initialized']=True
 s['buildings_expanded']=True

def hands():return s.setdefault('hands',{})
def bagcount(i):return len(s['bag'].get(i,[]))
def count(i):return bagcount(i)+len(hands().get(i,[]))
def canbag(i,n=1):
 if i in HEAVY:return False
 if weight()+W.get(i,.2)*n>65:return False
 if i in ('small_stick','rope') and bagcount(i)+n>10:return False
 if i in ('stick','bamboo_stick') and bagcount('stick')+bagcount('bamboo_stick')+n>10:return False
 for group,cap in ((TOOLS,4),(BLADES,1),(FIRETOOLS,4)):
  if i in group and sum(bagcount(k) for k in group)+n>cap:return False
 return True
def canhold(i,n=1):return i in HEAVY and i!='mud' and not any(v for k,v in hands().items() if k!=i) and len(hands().get(i,[]))+n<=HEAVY[i]
# v0.15 food preservation; hours, None means nonperishable.
SHELF_LIFE={'banana':48,'nut':72,'coconut':None,'brazil_nut':None,'coconut_flesh':48,'raw_meat':20,'capybara_meat':20,'tapir_meat':20,'peccary_meat':20,'fish':None,'fish_fillet':20,'cooked_meat':48,'cooked_fish':48,'dried_meat':124,'smoked_meat':96,'mushroom':24,'blue_mushroom':24,'yellow_mushroom':33,'orange_fruit':48,'soursop':48,'monstera_fruit':None,'canned_food':None,'honey':None,'cassava':48,'malanga':48,'heart_of_palm':48,'water_lily':48,'crop':48,'brazil_kernel':48}
FOOD['smoked_meat']=(0,9,36,0,96);FOOD['brazil_kernel']=(1,35,2,0,48)
W.update({'smoked_meat':1.2,'brazil_kernel':.1})
HARVEST['brazil_nut']={'brazil_kernel':1,'brazil_nut_shell':1}
FERT.update({'compost':100,'spoiled_coconut_flesh':8,'spoiled_brazil_kernel':4})
COMPOST.update({'spoiled_meat','spoiled_coconut_flesh','spoiled_brazil_kernel'})
# v0.24: food values; tuple is carb,fat,protein,water,shelf hours.
FOOD.update({'nut':(0,15,0,0,72),'coconut_flesh':(5,10,0,0,48),'coconut':(10,20,0,15,48),'orange_fruit':(6,0,0,8,16),'monstera_fruit':(25,0,15,0,48),'cassava':(60,0,0,0,48),'malanga':(50,0,0,0,48),'heart_of_palm':(45,0,2,0,48),'water_lily':(5,0,0,0,48),'capybara_meat':(0,25,86,0,20),'tapir_meat':(0,30,100,0,20),'peccary_meat':(0,20,75,0,20),'cooked_cassava':(60,0,0,0,36),'cooked_malanga':(50,0,0,0,36),'cooked_coconut_flesh':(5,10,0,0,28)})
FOOD_ENERGY={'blue_mushroom':10,'yellow_mushroom':2,'monstera_fruit':10,'cooked_meat':15,'cooked_fish':10,'dried_meat':8,'smoked_meat':10,'cooked_cassava':5,'cooked_malanga':5,'cooked_coconut_flesh':2}
FOOD_POISON={'cassava':3,'malanga':3}
FOOD_PARASITES={'mushroom':-1,'blue_mushroom':-2,'soursop':-2,**dict.fromkeys(('raw_meat','fish','fish_fillet','capybara_meat','tapir_meat','peccary_meat'),1)}
FOOD.update({'bird_egg':(0,4,8,0,24),'cooked_bird_egg':(0,4,8,0,48)})
FOOD['human_meat']=(0,8,30,0,20);SHELF_LIFE['human_meat']=20;W['human_meat']=1.5;FOOD_PARASITES['human_meat']=1
CARCASSES['native']={'human_meat':2,'bone':2,'skull':1}
CARCASSES['jaguar']['jaguar_trophy']=1
CARCASSES['peccary']['peccary_trophy']=1
ROTTEN_CARCASS={'bone':1,'maggots':2}
INSECT_BAIT={'larva','maggots'}
FRUIT_SCRAPS={'spoiled_banana','spoiled_coconut_flesh','spoiled_orange_fruit','spoiled_soursop','spoiled_fruit'}
HARVEST.update({item:{'larva':1} for item in FRUIT_SCRAPS})
FERT['spoiled_fruit']=8
COMPOST.update(FRUIT_SCRAPS)
for insect in INSECT_BAIT:
 FOOD[insect]=(0,0,8,0,None)
 FOOD['cooked_'+insect]=(0,0,5,0,None)
 W[insect]=W['cooked_'+insect]=.1
W['dead_bird']=2.2
FOOD['turtle_meat']=(0,0,60,0,20);SHELF_LIFE['turtle_meat']=20;W['turtle_meat']=2.5;FOOD_PARASITES['turtle_meat']=1
MEAT_TYPES={'turtle_meat':((0,48),(0,45),(0,42)),'human_meat':((10,40),(8,35),(8,32)),'capybara_meat':((20,68),(18,64),(17,60)),'tapir_meat':((24,80),(22,75),(21,70)),'peccary_meat':((16,60),(15,56),(14,52))}
PREP_SANITY={'cooked':5,'smoked':4,'dried':3}
for meat,values in MEAT_TYPES.items():
 for method,(fat,protein),life,energy in zip(('cooked','smoked','dried'),values,(48,96,124),(15,10,8)):
  name=method+'_'+meat;FOOD[name]=(0,fat,protein,0,life);SHELF_LIFE[name]=life;FOOD_ENERGY[name]=energy;W[name]=W.get({'cooked':'cooked_meat','smoked':'smoked_meat','dried':'dried_meat'}[method],1)
for name,life in {'mushroom':28,'blue_mushroom':28,'soursop':16,'orange_fruit':16,'yellow_mushroom':28,'cooked_cassava':36,'cooked_malanga':36,'cooked_coconut_flesh':28}.items():SHELF_LIFE[name]=life
for name in ('cooked_cassava','cooked_malanga','cooked_coconut_flesh'):W[name]=W.get(name.removeprefix('cooked_'),.2)
RAW_COOKABLE=('turtle_meat','human_meat','raw_meat','fish','fish_fillet','capybara_meat','tapir_meat','peccary_meat','cassava','malanga','coconut_flesh','bird_egg',*sorted(INSECT_BAIT))
def prepared(i,method):
 if i in MEAT_TYPES:return method+'_'+i
 if i in ('cassava','malanga','coconut_flesh','bird_egg') or i in INSECT_BAIT:return 'cooked_'+i
 if i in ('fish','fish_fillet') and method=='cooked':return 'cooked_fish'
 return method+'_meat'
def apply_food(i,t):
 for k,v in zip(('carb','fat','protein','water'),FOOD[i][:4]):t[k]+=v
 t['energy']+=FOOD_ENERGY.get(i,0);t['sanity']+=SANITY_FOOD.get(i,0)
 s['food_poison']=s.get('food_poison',0)+FOOD_POISON.get(i,0)
COMPOST.update(FOOD)
def expiry(i):
 life=SHELF_LIFE.get(i,FOOD[i][4] if i in FOOD else None)
 return -1 if life is None else s['time']+life
def spoiled_as(i):
 if i in ('monstera_fruit','coconut'):return 'spoiled_fruit'
 return 'dry_leaf_bundle' if i=='small_leaf_pile' else 'spoiled_'+i if 'spoiled_'+i in FERT else 'spoiled_meat' if 'meat' in i or 'fish' in i else 'spoiled'
def decay_stock(stock):
 for k,v in list(stock.items()):
  if k in SHELF_LIFE and SHELF_LIFE[k] is None:
   stock[k]=[-1]*len(v);continue
  expired=sum(0<=x<=s['time'] for x in v)
  stock[k]=[x for x in v if x<0 or x>s['time']]
  if expired:stock.setdefault(spoiled_as(k),[]).extend([-1]*expired)
def freshness(stock):
 return {k:['永久' if x<0 else round(max(0,x-s['time']),2) for x in v] for k,v in stock.items() if k in FOOD and v}
def receive(i,vals):
 if i in HEAVY:
  if not canhold(i,len(vals)):return False
  hands().setdefault(i,[]).extend(vals)
 else:
  if not canbag(i,len(vals)):return False
  s['bag'].setdefault(i,[]).extend(vals)
 if vals and i in ITEM_BLUEPRINTS:learn_blueprints(ITEM_BLUEPRINTS[i])
 return True
def source(i):return hands() if i in HEAVY else s['bag']
def bins(c):return c.setdefault('storage_bins',{})
def accepts(b,i):
 if b=='chest':return i not in HEAVY and i not in TOOLS|BLADES
 if b in ('shelf','hanging_shelf','bamboo_shelf','bamboo_hanging_shelf','basket_small','basket_large','table','nightstand'):return i not in HEAVY and i not in TOOLS|BLADES|{'stick','small_stick','bamboo_stick','rope'}
 return b in RACKS and i in RACKS[b][0]
def room(b,stock,i,n):
 if not accepts(b,i):return False
 if b=='chest':return sum(W.get(k,.2)*len(v) for k,v in stock.items())+W.get(i,.2)*n<=50 and sum(map(len,stock.values()))+n<=100
 if b=='stand_leaf':return len(stock.get(i,[]))+n<=30
 if b=='stand_big':return sum(len(v)/{'big_stone':20,'green_coconut':50,'mud_brick':8}[k] for k,v in stock.items())+n/{'big_stone':20,'green_coconut':50,'mud_brick':8}[i]<=1.000001
 return sum(map(len,stock.values()))+n<=RACKS[b][1]
def migrate():
 for k in HEAVY:
  v=s['bag'].pop(k,[])
  if v:ground().setdefault(k,[]).extend(v)
 for z in s['camps'].values():
  for k,v in z.pop('stock',{}).items():
   if v:z.setdefault('ground',{}).setdefault(k,[]).extend(v)
def local_sites():
 c=camp()
 if 'sites' not in c:
  biome=cell(s['x'],s['y']);types=['empty','empty','small_tree','tree','bush','palm','banana_tree','rock','large_tree','giant_tree']
  if biome=='river':types+=['water']*5+['empty']*2
  if biome=='grove':types+=['bamboo_cluster','bamboo_tree','bamboo_cluster']*2
  if biome=='ridge':types+=['rock']*3
  # Preserve old site numbering; new cells receive variable additional vegetation.
  if key() not in s.get('legacy_resource_cells',[]):
   rr=random.Random(f"{s['seed']}:{key()}:vegetation-v25")
   if key()!='46,26':
    # Construction plots abstract larger vegetation; ordinary gatherable nodes are separate.
    ranges={'forest':{'small_tree':(1,3),'tree':(1,3),'bush':(1,3),'palm':(0,2),'banana_tree':(0,2),'rock':(0,2),'large_tree':(0,2),'giant_tree':(0,1)},
     'river':{'small_tree':(0,2),'tree':(0,2),'bush':(1,2),'palm':(0,2),'banana_tree':(0,1),'rock':(2,4),'large_tree':(0,1),'giant_tree':(0,1),'water':(4,6)},
     'grove':{'small_tree':(0,2),'tree':(0,1),'bush':(0,2),'palm':(0,2),'banana_tree':(0,2),'rock':(0,1),'large_tree':(0,1),'bamboo_cluster':(3,5),'bamboo_tree':(1,3)},
     'ridge':{'small_tree':(0,2),'tree':(0,2),'bush':(0,2),'palm':(0,1),'banana_tree':(0,1),'rock':(3,6),'large_tree':(0,1),'giant_tree':(0,1)}}[biome]
    types=['empty']*(4 if biome=='river' else 2)
    for terrain,(lo,hi) in ranges.items():types.extend([terrain]*rr.randint(lo,hi))
  c['sites']=[{'terrain':k,'buildings':[],'project':None} for k in types]
  # legacy buildings retained on separate grandfathered plots, with no material changes
  legacy=[k for k in BUILD if c.get(k)]
  if legacy or c.get('projects'):
   c['sites'].append({'terrain':'empty','buildings':legacy,'project':None,'legacy':True})
  for k in c.get('projects',{}):c['sites'].append({'terrain':'empty','buildings':[],'project':k,'legacy':True})
 sites=c['sites']
 if not any('exit_direction' in site for site in sites):
  for direction in DIRECTIONS:
   route=terrain_exit(s['x'],s['y'],direction)
   if route and route[2]!='trail':
    kind=route[2]
    terrain=('mountain_edge' if direction=='E' else 'valley_wall') if kind=='cliff' else kind
    sites.append({'terrain':terrain,'exit_direction':direction,'buildings':[],'project':None})
 return sites
# v0.25: independent local resource nodes. Values are adaptation parameters,
# not extracted Green Hell spawn tables. (min nodes, max nodes, hours, min yield, max yield)
RESOURCE_GROUPS={
 'stick':(2,5,12,1,3),'small_stick':(1,3,12,1,2),'stone':(1,3,24,1,2),'small_stone':(1,3,24,1,3),'big_stone':(0,2,48,1,1),
 'rope':(2,4,24,1,3),'leaf':(2,4,24,1,3),'tinder':(1,2,24,1,2),'dry_leaf_bundle':(1,2,24,1,2),'feather':(0,2,24,1,2),'bird_nest':(0,1,48,1,1),'wood_resin':(0,1,72,1,1),
 'banana':(0,2,48,2,5),'nut':(0,2,48,1,2),'brazil_nut':(0,1,72,1,2),'green_coconut':(0,2,48,1,2),'orange_fruit':(0,2,48,1,3),'soursop':(0,1,72,1,2),'monstera_fruit':(0,1,96,1,1),
 'mushroom':(1,3,24,1,3),'blue_mushroom':(0,1,48,1,3),'yellow_mushroom':(0,2,24,1,3),
 'molineria':(0,2,48,1,3),'tobacco':(0,1,48,1,3),'lily_leaf':(0,1,48,1,2),'herb_leaf':(0,1,48,1,2),'psychotria_berry':(0,1,72,1,2),'quassia_flower':(0,1,72,1,2),'monstera_flower':(0,1,72,1,1),
 'cassava':(0,1,72,1,1),'malanga':(0,1,72,1,1),'heart_of_palm':(0,1,96,1,1),'water_lily':(0,2,48,1,2),
 'iron_ore':(0,2,72,1,2),'obsidian':(0,1,72,1,1),'charcoal':(0,1,72,1,1),'frog':(0,1,24,1,1),'hive':(0,1,96,1,1),'anthill':(0,1,48,1,1),'fish':(2,4,24,1,2),'game':(1,3,48,1,1)}
BIOMES['river'].append('turtle')
BIOMES['forest'].extend(['dead_bird','rotten_carcass'])
BIOMES['grove'].extend(['dead_bird','rotten_carcass'])
RESOURCE_GROUPS.update({'turtle':(1,1,72,1,1),'dead_bird':(0,1,72,1,1),'rotten_carcass':(0,1,96,1,1)})
STUMP_TREES={'small_tree','tree','palm','banana_tree','bamboo_cluster','bamboo_tree'}
STUMP_LARVA_HOURS=24
REGROW_HOURS={'small_tree':120,'tree':120,'palm':120,'banana_tree':120,'bamboo_cluster':120,'bamboo_tree':120,'bush':48,'rock':72}
SOURCE_TERRAIN={'banana':{'banana_tree'},'nut':{'palm'},'green_coconut':{'palm'},'brazil_nut':{'large_tree','giant_tree'},'blue_mushroom':{'large_tree','giant_tree'},'heart_of_palm':{'palm'}}
def resource_name(i):return 'green_coconut' if i=='coconut' else i
def resource_spec(i):
 i=resource_name(i);lo,hi,delay,y0,y1=RESOURCE_GROUPS.get(i,(0,1,48,1,2));b=cell(s['x'],s['y'])
 if i in ('stone','small_stone','big_stone'):
  if b in ('river','ridge'):lo+=1;hi+=2
  elif b=='grove':lo=max(0,lo-1);hi=max(1,hi-1)
 if b=='grove' and i in ('banana','nut','green_coconut'):lo+=1;hi+=1
 if b=='river' and i=='green_coconut':hi+=1
 if i=='game' and b=='ridge':lo=0;hi=1
 if b=='forest' and i in ('rope','molineria','mushroom'):hi+=1
 return lo,hi,delay,y0,y1
def local_resource(i):
 i=resource_name(i);b=cell(s['x'],s['y'])
 if i in ('fish','turtle') and not seasonal_water():return []
 if i not in BIOMES[b] and i!='game':return []
 lo,hi,delay,y0,y1=resource_spec(i)
 rr=random.Random(f"{s['seed']}:{key()}:{i}:density-v25")
 count=rr.randint(lo,hi)
 if key()=='46,26' and i in ('banana','green_coconut','molineria'):count=max(1,count)
 # Plants require a surviving appropriate source. Clearing/building cannot generate fruit from nothing.
 if i in SOURCE_TERRAIN:
  candidates=[j for j,q in enumerate(local_sites()) if q['terrain'] in SOURCE_TERRAIN[i] or q.get('regrow') in SOURCE_TERRAIN[i]]
  rr.shuffle(candidates);nodes=[j for j in candidates[:count] if local_sites()[j]['terrain'] in SOURCE_TERRAIN[i]]
 else:nodes=list(range(count))
 records=camp().get('resource_nodes',{}).get(i,{})
 old=max(s['used'].get(key()+i,-1e9),s['used'].get(key()+'coconut',-1e9) if i=='green_coconut' else -1e9,s['used'].get(key()+'palm_coconut',-1e9) if i=='green_coconut' else -1e9)
 return [(j,max(0,records.get(str(j),old)+delay-s['time'])) for j in nodes]
def resource_take(i):
 name=resource_name(i);nodes=local_resource(name)
 if not nodes:die('本格没有这种资源点')
 j=next((j for j,left in nodes if left<=1e-8),None)
 if j is None:die('资源尚未恢复，最近 %.1f 小时'%min(left for _,left in nodes))
 return name,j
def resource_mark(name,j):
 camp().setdefault('resource_nodes',{}).setdefault(name,{})[str(j)]=s['time']
def resource_report():
 out={}
 for i in sorted((set(resource_name(k) for k in BIOMES[cell(s['x'],s['y'])])|{'game'})-{'mud'}):
  nodes=local_resource(i)
  if nodes:out[i]={'ready':sum(left<=1e-8 for _,left in nodes),'total':len(nodes),'next_hours':round(min(left for _,left in nodes),1)}
 return out
def stump_larvae(q):
 if q.get('regrow') not in STUMP_TREES or q.get('project') or q['buildings']:return None
 first_larva=q['regrow_at']-REGROW_HOURS[q['regrow']]+STUMP_LARVA_HOURS
 return max(0,max(first_larva,q.get('larva_ready_at',first_larva))-s['time'])
def surface_findings(c):
 found={item:sum(left<=1e-8 for _,left in local_resource(item)) for item in ('dead_bird','rotten_carcass')}
 stumps=[(j,round(left,1),round(q['regrow_at']-s['time'],1))
         for j,q in enumerate(local_sites()) if (left:=stump_larvae(q)) is not None]
 corpses=[(z['species'],'新鲜' if z['expires']>s['time'] else '腐烂') for z in c.get('carcasses',[])]
 print('野外发现',found,'地面动物尸体',corpses)
 if stumps:print('树桩（地块编号、幼虫剩余小时、树木再生剩余小时）',stumps)
def covered_site(c,idx):
 sites=c.get('sites',[])
 return isinstance(idx,int) and 0<=idx<len(sites) and bool(set(sites[idx]['buildings']) & COVER_STRUCTURES)
def completed_roof_nearby():
 x,y=s['x'],s['y']
 for dx,dy in ((0,0),(-1,0),(1,0),(0,-1),(0,1)):
  z=s['camps'].get(f'{x+dx},{y+dy}',{})
  if 'sites' in z:
   if any(COVER_STRUCTURES.intersection(q.get('buildings',())) for q in z['sites']):return True
  elif any(z.get(b) for b in COVER_STRUCTURES):
   return True  # Old saves may store completed structures without site records.
 return False
def set_checkpoint():
 s['checkpoint']={k:v for k,v in s.items() if k!='checkpoint'}
def facility_family(b):
 base=FACILITY_VARIANTS.get(b,b)
 return {base}|{variant for variant,original in FACILITY_VARIANTS.items() if original==base}
def has_facility(c,b):
 return any(c.get(v) for v in facility_family(b))
def facility_site(c,b):
 return next((j for j,q in enumerate(c.get('sites',[])) if b in q['buildings']),None)
def sheltered(c,b):
 return any(covered_site(c,facility_site(c,v)) for v in facility_family(b))
def fire_sheltered(c):
 return any(sheltered(c,b) for b in FIRES) or c.get('fireside_wall',False)
def plot_site(c,q):
 same=[v for v in plots(c) if v['box']==q['box']]
 n=next((j for j,v in enumerate(same) if v is q),0)
 sites=[j for j,v in enumerate(c.get('sites',[])) if q['box'] in v['buildings']]
 return sites[n] if n<len(sites) else None
def ground_site(idx):
 if idx is None:return None
 site_at(idx);return int(idx)
def site_at(idx):
 try:
  n=int(idx);assert n>=0;return local_sites()[n]
 except (ValueError,IndexError,AssertionError):die('地块编号无效，使用 sites')
def placement(b,idx=None):
 sites=local_sites()
 def valid(q):
  if any(q.get('objects',{}).values()):return False
  if q.get('project'):return q['project']==b
  bs=set(q['buildings']);terrain=q['terrain']
  if b in bs:return False
  if b in FLOAT:return terrain=='water' and not bs
  if b in TREE:return terrain==('giant_tree' if 'treehouse' in b else 'large_tree') and not bs
  if b in WATERBUILD:return terrain=='water' and not bs
  if b in ATTACH:
   if not bs&SUPPORT:return False
   if b=='climbing_rope':return bool(bs&TREE)
   if b=='footbridge':return bool(bs&TREE) and sum(bool(set(z['buildings'])&TREE) for z in sites)>=2
   if b in ('ladder','bamboo_ladder','cargo_elevator'):return bool(bs&(FLOORS|TREE))
   if b in DOORS:return bool(bs&DOORWAYS)
   if b=='hanging_skull':return bool(bs&(ROOFS|FLOORS))
   if b in WALL_DECOR|{'torch_holder'}:return bool(bs&({'wall','bamboo_wall','mud_wall','half_wall','bamboo_half_wall','window_wall','bamboo_window_wall','mud_window_wall'}|DOORWAYS))
   if b=='mud_wall':return 'wall' in bs
   return True
  if b in SUPPORT:return terrain=='empty' and not bs
  if not bs:return terrain=='empty'
  return bool(bs&SUPPORT) and ((bs&{'frame','bamboo_frame','tri_frame','bamboo_tri_frame','shed','bamboo_shed','lookout'} and terrain=='empty') or bs&FLOORS) and not any(x not in SUPPORT|ATTACH for x in bs)
 if idx is not None:
  q=site_at(idx)
  if not valid(q):die('地块被占用、地形不符或缺少支撑/地板')
  return q
 q=next((z for z in sites if z.get('project')==b),None) or next((z for z in sites if valid(z)),None)
 if q is None:die('没有适合的空地，使用 sites / clear / 建造支撑结构')
 return q
def finish_site(q,b):
 q['project']=None;q['buildings'].append(b);q.pop('regrow',None);q.pop('regrow_at',None);q.pop('larva_ready_at',None)
 if b=='parrot_nest':q['nest_ready_at']=s['time']+PARROT_SETTLE_HOURS
 if b=='pen':learn_blueprints(('trough','water_trough','insect_trough'))
 if b in ('wall','bamboo_wall','mud_wall'):learn_blueprints(('workbench',))
 if b=='workbench':learn_blueprints(DECOR|{'torch_stand','torch_holder'})
 if b=='stone_ring':learn_blueprints(('campfire',))
def ground():return camp().setdefault('ground',{})
def produce(items):
 for k,n in items.items():
  for _ in range(n):
   if not add(k):ground().setdefault(k,[]).append(expiry(k) if k in FOOD else s['time']+12 if k=='small_leaf_pile' else -1)
 print('获得/落地',items)
# Negative values below -1 encode individual durability, not expiry.
def encode_dur(d):return -1-max(1,min(100,int(d)))
def decode_dur(v):return int(-v-1) if v < -1 else 100
def durable_items():return {k:[decode_dur(v) for v in s['bag'].get(k,[])] for k in sorted(DURABLE) if has(k)}
def migrate_durability():
 old=s.pop('durability',{})
 def convert(stock,legacy=False):
  for k in DURABLE & stock.keys():
   stock[k]=[encode_dur(old.get(k,WEAPONS.get(k,(0,35))[1]) if legacy else 100) if v==-1 else v for v in stock[k]]
 convert(s['bag'],True)
 for camp_data in s['camps'].values():
  convert(camp_data.get('ground',{}))
  for stock in camp_data.get('storage_bins',{}).values():convert(stock)
  for site in camp_data.get('sites',[]):convert(site.get('objects',{}))
 s.setdefault('craft_count',0);s.setdefault('craft_types',{})
def craft_quality(k):
 base=min(55,WEAPONS.get(k,(0,30))[1])
 return min(100,base+s['craft_count']//3+3*s['craft_types'].get(k,0))
def wear(k,cost):
 vals=s['bag'].get(k,[])
 if not vals:die('缺少工具 '+k)
 idx=max(range(len(vals)),key=lambda j:decode_dur(vals[j]))
 d=decode_dur(vals[idx])-1
 if d<=0:vals.pop(idx);print('工具损坏',k)
 else:vals[idx]=encode_dur(d);print('使用',k,'剩余耐久',d)
 return d
def tool_use(groups,preferred=None):
 choices={k:cost for group,cost in groups for k in group if has(k)}
 if preferred and preferred not in choices:die('指定工具不适用或未持有')
 if not choices:die('需要适用工具: '+str(sorted({k for group,_ in groups for k in group})))
 tool=preferred or min(choices,key=lambda k:(choices[k],k))
 wear(tool,choices[tool])
 return tool

def axe_use():return tool_use([(AXES,5)])
def tinder_take(name):
 if name not in TINDER:die('指定引火物: '+str(sorted(TINDER)))
 take(name)

def plots(c):
 if 'plots' not in c:
  c['plots']=[{'box':b,'crop':None,'soil':0,'fert':0,'growth':0,'repeat':False,'tilled':True} for b in ('plot','large_plot') if c.get(b)]
  if c.get('planted') and c['plots']:
   q=next((q for q in c['plots'] if q['box']=='large_plot'),c['plots'][0]);q.update(crop='banana',soil=c.get('soil',0),fert=100 if c.get('fertilized') else 0,growth=c.get('growth',0)*1.5)
  for k in ('planted','soil','fertilized','growth','ripe'):c.pop(k,None)
 return c['plots']
def new_plot(c,b):
 plots(c).append({'box':b,'crop':None,'soil':0,'fert':0,'growth':0,'repeat':False,'tilled':True});c[b]=True
def crop_goal(q):
 crop=q['crop']
 hours=LEGACY_CROP_HOURS.get(crop,CROPS[crop][4:])
 return q.get('growth_goal',hours[int(q['repeat'])])

def farm_tick(c,h):
 for q in plots(c):
  if not c.get(q['box']):continue
  dt=h
  if s['weather']!='晴' and not covered_site(c,plot_site(c,q)):q['soil']=min(100,q['soil']+10*h)
  wet=min(dt,q['soil']/2);q['soil']=max(0,q['soil']-2*dt)
  if q['crop']:
   goal=crop_goal(q)
   boost=min(wet,q['fert']/1.5);actual=min(wet,max(0,goal-q['growth']))
   q['growth']=min(goal,q['growth']+actual+.5*min(boost,actual));q['fert']=max(0,q['fert']-1.5*min(boost,actual))
 if c.get('composter') and c.get('compost_stock',0)>=100:c['compost_left']=max(0,c.get('compost_left',24)-h)
def getplot(c,idx):
 try:
  n=int(idx);q=plots(c)[n];assert n>=0 and c.get(q['box']);return q
 except (ValueError,IndexError,AssertionError):die('无此种植箱，先用 plots 查询编号')

ANIMAL_DUNG_DANGER=8.
ANIMAL_DIRTY_DEATH_HOURS=24.
ANIMAL_RECOVERY_HOURS=6.
ANIMAL_DIRTY_TRUST=.08
MISCARRIAGE_DAY=24.

def miscarriage_chance(trust):
 return 0. if trust>=90 else .05 if trust>=75 else .15 if trust>=60 else .35 if trust>=40 else .60

def feed_water_trough(c,args):
 if not c.get('water_trough') or not args or len(args)>2:die('需要饮水槽和水，使用 water_animals 容器编号 [水量]')
 value=args[0];space=max(0,100-c.get('troughwater',0))
 if space<=1e-6:die('饮水槽已满')
 if value.isascii() and value.isdigit():
  src=water_source(value)
  q=src['quality'];n=min(space,src['volume'],water_units(args[1] if len(args)>1 else None,src['volume']))
  debit_water(src,n)
 elif value in WATERS and len(args)==1:
  q=value
  if has(q):
   if space<25-1e-6:die('不足一份饮水空间；可用编号倒少量水')
   n=25.;take(q)
  else:
   # Legacy single-argument clients can use matching carried water, without
   # requiring the numbered/optional-amount syntax. Never take soup or camp vessels.
   candidates=[(k,v) for k,v in vessels().items() if v.get('where')=='bag' and v.get('quality')==q and not v.get('ingredient') and v.get('volume',0)>0]
   if not candidates:die('背包缺少 '+q+'；地面或火上容器请用 containers 查编号，再用 water_animals 编号 [水量]')
   cid,src=min(candidates,key=lambda kv:(0,int(kv[0])) if kv[0].isascii() and kv[0].isdigit() else (1,kv[0]))
   n=min(space,src['volume'],25.);debit_water(src,n)
   print('兼容旧指令：使用随身容器',cid)
 else:die('需要饮水槽和水，使用 water_animals 容器编号 [水量]')
 c['troughwater']=min(100,c.get('troughwater',0)+n)
 if q=='dirty_water':c['trough_dirty']=c.get('trough_dirty',0)+n
 print('饮水槽补水',round(n,2),'单位；水质',q)

CAPTURABLE={'capybara','tapir','peccary','anteater','armadillo','small_armadillo','large_armadillo'}
SNARE_SPECIES=('capybara','tapir','peccary','armadillo')
SEDATION_HOURS=3.
BOUND_WILD_HOURS=12.

def create_live_capture(c,species,r,bound=False):
 c['live_capture']={'species':armadillo_species(r) if species=='armadillo' else species,
                    'sex':r.choice(['M','F']),'food':80.,'water':80.,'trust':0.,'age':72.,
                    'bound':bound,'catch_until':s['time']+(BOUND_WILD_HOURS if bound else SEDATION_HOURS)}
 return c['live_capture']

def live_capture(c):
 z=c.get('live_capture')
 return z if z and z.get('catch_until',0)>s['time']+1e-8 else None

def animal_label(z):
 return z.get('name',z['species'])

def pen_slots(c):
 animals=c.get('animals',[])
 return len(animals)+sum(z.get('pregnant',0)>0 for z in animals)

def animal_handling(cmd,args,c):
 if cmd in ('untie_animal','whistle'):
  if len(args)!=1 or not args[0].isascii() or not args[0].isdigit():
   die('用 '+cmd+' 围栏内动物编号')
  animals=c.get('animals',[]);idx=int(args[0])
  if idx>=len(animals):die('指定动物编号，从0开始')
  z=animals[idx]
  if cmd=='untie_animal':
   if not z.get('bound'):die('这只动物没有绑绳')
   z.pop('bound');print('已解绳，动物开始在栏内生活：',animal_label(z))
  else:
   if s.get('following_animal') or s.get('carried_animal'):die('先安置正在跟随或搬运的动物')
   if z.get('bound') or z['trust']<80:die('需要已解绳、信任达到80的动物')
   s['following_animal']=animals.pop(idx);print('动物开始跟随：',animal_label(z))
  return
 if args:die('用 '+cmd+'，不需要额外参数')
 if cmd=='pen_animal':
  if not c.get('pen'):die('本地需要围栏')
  k='carried_animal' if s.get('carried_animal') else 'following_animal'
  z=s.get(k)
  if not z:die('没有正在搬运或跟随的动物')
  if pen_slots(c)+1+int(z.get('pregnant',0)>0)>6:die('围栏已满（含待出生幼崽）')
  c.setdefault('animals',[]).append(s.pop(k))
  print('已带入围栏，编号',len(c['animals'])-1,'；用 untie_animal 解绳' if z.get('bound') else '；已停止跟随')
  return
 if cmd=='drop_animal':
  z=s.get('carried_animal')
  if not z:die('没有正在搬运的动物')
  if live_capture(c):die('此处已有一只待处理的动物')
  c['live_capture']=s.pop('carried_animal');z['catch_until']=s['time']+BOUND_WILD_HOURS
  print('已把捆住的动物放下，可重新搬运。');return
 z=live_capture(c)
 if not z:die('附近没有待处理的活捉动物')
 if cmd=='tie_animal':
  if z.get('bound'):die('这只动物已经捆住')
  take('rope');z['bound']=True;z['catch_until']=s['time']+BOUND_WILD_HOURS
  print('已捆住',animal_label(z),'；用 carry_animal 搬运')
 elif cmd=='carry_animal':
  if not z.get('bound'):die('先用 tie_animal 把动物捆住')
  if s.get('carried_animal') or s.get('following_animal'):die('先安置正在搬运或跟随的动物')
  s['carried_animal']=c.pop('live_capture');z.pop('catch_until',None)
  print('已抱起',animal_label(z),'；可移动到围栏后执行 pen_animal')

def travel_animal_tick(h):
 for k in ('carried_animal','following_animal'):
  z=s.get(k)
  if not z:continue
  z['age']+=h;z['food']=max(0,z['food']-h*1.2);z['water']=max(0,z['water']-h*1.5)
  if min(z['food'],z['water'])<=0:
   s.pop(k);print('搬运或跟随中的动物因饥饿或缺水死亡（无可采收尸体）：',animal_label(z))

def animal_tick(c,h,coord):
 animals=c.get('animals',[])
 time=s['time']-h
 while h>1e-8:
  dt=min(1,h);h-=dt;time+=dt
  if c.get('water_trough') and s['weather']!='晴' and not sheltered(c,'water_trough'):c['troughwater']=min(100,c.get('troughwater',0)+dt*10)
  rate=.1*len(animals);dung0=c.get('dung',0)
  if animals:c['dung']=dung0+dt*rate
  danger_time=dt if dung0>=ANIMAL_DUNG_DANGER else max(0,dt-(ANIMAL_DUNG_DANGER-dung0)/rate) if rate else 0
  newborn=[];survivors=[]
  for idx,z in enumerate(animals):
   z['age']+=dt;z['food']=max(0,z['food']-dt*1.2);z['water']=max(0,z['water']-dt*1.5)
   if z.get('bound'):
    if min(z['food'],z['water'])>0:survivors.append(z)
    else:print('未解绳的动物因饥饿或缺水死亡（无可采收尸体）：',animal_label(z))
    continue
   if z['species']=='anteater' and c.get('insect_trough'):
    food=min(100-z['food'],c.get('insect_feed',0));z['food']+=food;c['insect_feed']=c.get('insect_feed',0)-food
   dirty_used=0.
   for stat,stock,facility in [('food','feedstock','trough'),('water','troughwater','water_trough')]:
    if c.get(facility):
     reserve=c.get(stock,0);q=min(100-z[stat],reserve)
     if stat=='water' and reserve>0:
      dirty=min(reserve,c.get('trough_dirty',0));dirty_used=q*dirty/reserve
      c['trough_dirty']=max(0,dirty-dirty_used)
     z[stat]+=q;c[stock]=max(0,reserve-q)
   name=z.get('name',z['species'])
   if min(z['food'],z['water'])<=0:
    print('动物死亡（'+('饥饿' if z['food']<=0 else '缺水')+'，无可采收尸体）：',name);continue
   if dung0+dt*rate>=ANIMAL_DUNG_DANGER-1e-8:
    if not z.get('sick'):print('动物因粪便堆积生病：',name)
    z['sick']=True;z['care_recovery_hours']=0.
    z['care_dirty_hours']=z.get('care_dirty_hours',0.)+danger_time
    if z['care_dirty_hours']>=ANIMAL_DIRTY_DEATH_HOURS-1e-8:
     print('动物因积粪中毒死亡（无可采收尸体）：',name);continue
   else:
    z['care_dirty_hours']=0.
    if z.get('sick'):
     z['care_recovery_hours']=z.get('care_recovery_hours',0.)+dt if min(z['food'],z['water'])>30 else 0.
     if z['care_recovery_hours']>=ANIMAL_RECOVERY_HOURS-1e-8:
      z['sick']=False;z.pop('care_recovery_hours',None);print('动物已恢复：',name)
   healthy=min(z['food'],z['water'])>30 and not z.get('sick')
   trust_delta=(0. if dirty_used>1e-8 else dt*.5) if healthy else -dt
   z['trust']=max(0,min(100,z['trust']+trust_delta-dirty_used*ANIMAL_DIRTY_TRUST))
   survivors.append(z)
   remaining=z.get('pregnant',0)
   if remaining>0:
    gest=GEST.get(z['species'],remaining)
    next_check=z.get('pregnancy_check_wait',MISCARRIAGE_DAY-(max(0,gest-remaining)%MISCARRIAGE_DAY))
    advance=min(dt,remaining)
    z['pregnant']=max(0,remaining-dt)
    if next_check<=advance+1e-8:
     rr=random.Random(f"{s['seed']}:{coord}:{time-dt+next_check:.6f}:{idx}:miscarriage")
     if rr.random()<miscarriage_chance(z['trust']):
      z['pregnant']=0;z.pop('pregnancy_check_wait',None);print('动物流产：',name);continue
     next_check+=MISCARRIAGE_DAY
    if z['pregnant']<=1e-8:
     z['pregnant']=0;z.pop('pregnancy_check_wait',None)
     newborn.append({'species':z['species'],'sex':rng().choice(['M','F']),'food':90,'water':90,'trust':50,'age':0});print('动物产仔:',z['species'])
    else:z['pregnancy_check_wait']=next_check-advance
   elif healthy and z['sex']=='F' and z['species'] in GEST and z['age']>=48 and z['trust']>=95 and len(animals)+sum(q.get('pregnant',0)>0 for q in animals)+len(newborn)<6 and any(q['species']==z['species'] and q['sex']=='M' and q['age']>=48 and q['trust']>=95 and max(q['trust'],z['trust'])>=100 and min(q['food'],q['water'])>30 and not q.get('sick') and not q.get('bound') for q in animals):
    z['pregnant']=GEST[z['species']];z['pregnancy_check_wait']=MISCARRIAGE_DAY;print('动物怀孕:',z['species'])
  animals=survivors+newborn
 c['animals']=animals
def discover():
 loc=POI.get((s['x'],s['y']))
 if loc:
  if set(loc[1])-set(s.get('unlocked',[])):print('发现',loc[0])
  learn_blueprints(loc[1])
def die(msg): print(msg); raise SystemExit(1)
def save():
 path.parent.mkdir(parents=True,exist_ok=True); tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(s,ensure_ascii=False)); os.replace(tmp,path)
def armadillo_species(r):
 return 'large_armadillo' if r.random()<.15 else 'small_armadillo'
def rng(): return random.Random(f"{s['seed']}:{s['turn']}")
# New worlds use stable terrain at the starting areas and their water access.
START_AREAS={
 (46,25):('旧村河湾','river'),
 (45,26):('旧村东侧林缘','forest'),
 (47,26):('旧村西侧林缘','forest'),
 (49,27):('西段河滩','river'),
 (41,24):('东侧竹坡','grove'),
 (45,19):('北段岩脊','ridge'),
 (44,31):('南段浅滩','river'),
}
START_TERRAIN={coord:terrain for coord,(_,terrain) in START_AREAS.items()}
START_TERRAIN.update({(47,25):'river',(41,25):'river',(45,20):'river'})
VILLAGE_STARTS=((46,25),(45,26),(47,26))
REGIONAL_STARTS=((49,27),(41,24),(45,19),(44,31))
SPAWN_POOLS={
 'tourist':(*VILLAGE_STARTS,(44,31)),
 'walk':VILLAGE_STARTS,
 'welcome':(*VILLAGE_STARTS,*REGIONAL_STARTS),
 'king':REGIONAL_STARTS,
 'green_hell':REGIONAL_STARTS,
}
def cell(x,y):
 coord=(x,y)
 if coord==(46,26):return 'forest'
 if s.get('starting_areas') and coord in START_TERRAIN:return START_TERRAIN[coord]
 return random.Random(f"{s['seed']}:{x}:{y}").choice(list(BIOMES))

def choose_spawn(mode,settings,seed):
 if mode=='custom':
  if settings['permadeath'] or settings['nutrition']>1:mode='king'
  elif not settings['environment'] and not settings['predators'] and not settings['tribes']:mode='tourist'
  elif not settings['predators'] and not settings['tribes'] and settings['nutrition']<=.5:mode='walk'
  else:mode='welcome'
 return random.Random(f"{seed}:starting-areas").choice(SPAWN_POOLS[mode])
def key():return f"{s['x']},{s['y']}"
def camp():return s['camps'].setdefault(key(),{})
def add(i,n=1):
 return receive(i,[expiry(i) if i in FOOD else s['time']+12 if i=='small_leaf_pile' else encode_dur(100) if i in DURABLE else -1]*n)
def has(i,n=1):return count(i)>=n
def take(i,n=1):
 if not has(i,n):die('缺少 '+i)
 del source(i)[i][:n]
def weight():return sum(W.get(i,.2)*len(v) for i,v in s['bag'].items())+sum(W.get(v['item'],.2) for v in s.get('equipped_armor',{}).values())+sum(W.get(v['item'],.4)+v['volume']*.01 for v in s.get('containers',{}).values() if v['where']=='bag')
def armor_hit(limb,kind,damage):
 piece=s.setdefault('equipped_armor',{}).get(limb)
 if piece and kind in ('bleed','rash'):
  protection=ARMORS[piece['item']];piece['durability']-=max(1,math.ceil(damage*protection*2))
  blocked=rng().random()<protection
  print('护甲',limb,piece['item'],'耐久',max(0,piece['durability']),'阻挡伤口' if blocked else '未完全阻挡')
  if piece['durability']<=0:del s['equipped_armor'][limb];print('护甲损坏')
  if blocked:return
  damage*=1-protection
 s['wounds'].append({'limb':limb,'type':kind});s['stats']['health']-=damage

# v0.14: persistent individual liquid containers and local venom hazards.
CAPACITY={'shell':10,'bowl':10,'ceramic_pot':30,'turtle_shell':25,'ceramic_jar':100,'coconut_bidon':40}
PORTABLE_BIDONS={'coconut_bidon','ceramic_jar'}
FIRE_VESSELS={'shell','bowl','ceramic_pot','turtle_shell'}
POTTERY_RECIPES={'bowl':{'empty_mold':1,'water':1},'ceramic_pot':{'empty_mold':2,'water':1},'ceramic_jar':{'empty_mold':3,'water':1}}
W.update({'ceramic_pot':1.2,'ceramic_jar':1.4,'turtle_shell':.8})
WATER_SERVING=25.
FILTER_BATCH=10.
FILTER_INTAKE_CAPACITY=100.
FILTER_RATE=10.  # units per in-game hour for ordinary/bamboo filters

SOUPS={'turtle_meat':(0,0,60,0,5),'capybara_meat':(0,22,72,15,5),'tapir_meat':(0,26,90,15,5),'peccary_meat':(0,15,65,15,5),'raw_meat':(0,10,40,10,5),'fish':(0,5,25,5,1),'fish_fillet':(0,5,25,5,1),'cassava':(50,0,0,10,0),'malanga':(40,0,0,10,0),'bone':(0,10,15,5,0),'mushroom':(5,0,0,0,0),'blue_mushroom':(2,0,0,10,0),'yellow_mushroom':(5,0,0,0,0),'quassia_flower':(0,0,0,0,0),'tobacco':(0,0,0,0,0),'lily_leaf':(0,0,0,0,0),'water_lily':(5,0,0,0,0),'soursop':(16,0,0,0,0),'monstera_fruit':(25,0,15,15,5),'honey':(20,0,0,0,0),'orange_fruit':(5,0,0,0,0)}
def vessels():return s.setdefault('containers',{})
def local_vessel(v):return v['where']=='bag' or v.get('coord')==key()
def vessel(id):
 v=vessels().get(str(id))
 if not v or not local_vessel(v):die('容器不在此处')
 return v
def new_vessel(item,where,site=None):
 if item not in CAPACITY:die('指定容器：'+ ' / '.join(CAPACITY))
 if not has(item):die('缺少空容器')
 if where not in ('ground','fire','bag'):die('位置 ground/fire/bag')
 if where=='fire' and item not in FIRE_VESSELS:die('此容器不能上火')
 if where=='bag' and item not in PORTABLE_BIDONS:die('只有水壶或陶水瓶能装液带走')
 check_slot(where)
 take(item);s['container_seq']=s.get('container_seq',0)+1;id=str(s['container_seq']);vessels()[id]={'item':item,'where':where,'coord':key(),'site':site,'volume':0.,'quality':None,'ingredient':None,'progress':0.,'ready':False};print('容器编号',id)
def check_slot(where,exclude=None):
 if where!='fire':return
 c=camp()
 if not any(c.get(b) for b in FIRES):die('没有火堆')
 cap=4 if c.get('stone_ring') or c.get('grill') or c.get('campfire') or c.get('fireside_wall') else 2
 if sum(v['where']=='fire' and v.get('coord')==key() and k!=exclude for k,v in vessels().items())+len(camp().get('food_slots',[]))>=cap:die('烹饪槽已满')
def clear_liquid(v):v.update(volume=0.,quality=None,ingredient=None,progress=0.,ready=False)
def put_water(v,q,n):
 if v['ingredient']:die('不能给汤加水')
 if v['volume']>0 and v['quality']!=q:die('不同水质不可混装，先倒空')
 n=min(n,CAPACITY[v['item']]-v['volume']);v['volume']+=n
 if n:v['quality']=q
 return n
def water_units(raw,default):
 if raw is None:return default
 try:n=float(raw)
 except ValueError:die('水量必须大于零')
 if not math.isfinite(n) or n<=0:die('水量必须大于零')
 return n
def water_source(id,qualities=WATERS):
 v=vessel(id)
 if v.get('ingredient') or v.get('quality') not in qualities or v['volume']<=0:die('容器里没有符合要求的水，不能用汤')
 return v
def debit_water(v,n):
 v['volume']-=n
 v['progress']=0.
 if v['volume']<=1e-6:clear_liquid(v)

def filter_site(c):
 return next((j for j,q in enumerate(c.get('sites',[])) if any(c.get(b) and b in q['buildings'] for b in ('filter','bamboo_filter'))),None)

def filter_receivers(coord,site):
 if site is None:return []
 return [(k,v) for k,v in vessels().items() if v.get('coord')==coord and v['where']=='ground' and v.get('site')==site]

def filter_tick(c,coord,start,h):
 intake=c.get('filter_intake')
 if not intake:return
 site=filter_site(c)
 if site is None:return
 elapsed=min(h,max(0.,start+h-intake.get('ready_at',start)))
 if elapsed<=1e-8:return
 for _,dst in filter_receivers(coord,site):
  if dst['ingredient'] or (dst['volume']>0 and dst['quality']!='water'):continue
  if dst['volume']>=CAPACITY[dst['item']]-1e-8:continue
  amount=put_water(dst,'water',min(intake['volume'],elapsed*FILTER_RATE))
  intake['volume']-=amount
  if intake['volume']<=1e-8:c.pop('filter_intake',None)
  return  # one outlet; no spilling or conversion with no suitable receiver.

def load_filter(c,args,h):
 local_sites()
 site=filter_site(c)
 if site is None:die('需要已建成的普通或竹制净水器')
 intake=c.get('filter_intake')
 stored=intake['volume'] if intake else 0.
 free=FILTER_INTAKE_CAPACITY-stored
 if free<=1e-6:die('净水器入水槽已满，先等水滤出')
 i=args[0] if args else ''
 dst=None
 if i.isdigit():
  src=water_source(i,WATERS[1:])
  if len(args)>3:die('使用 filter_water 源容器编号 [接水容器编号或 load] [水量]')
  if len(args)>1 and args[1]!='load':
   if args[1]==i:die('不能用同一个容器倒水和接水')
   dst=vessel(args[1])
   if dst['where']=='fire' or dst['ingredient'] or (dst['volume']>0 and dst['quality']!='water'):die('接水容器不能在火上，且必须为空或装净水')
   if dst['volume']>=CAPACITY[dst['item']]-1e-6:die('接水容器已满，请选别的容器；也可用 load 先存入水')
  request=water_units(args[2] if len(args)>2 else None,src['volume'])
  amount=min(free,src['volume'],request)
  if amount<=1e-6:die('倒入水量太少')
  debit_water(src,amount)
 else:
  if len(args)>1:die('旧式用法：filter_water [unsafe_water/dirty_water]')
  quality=i or next((k for k in WATERS[1:] if has(k)),'dirty_water')
  if quality not in WATERS[1:]:die('指定待净化的污水或不卫生水')
  if free<WATER_SERVING-1e-6:die('入水槽不足一份空间；可用容器编号精确倒入')
  take(quality);amount=WATER_SERVING
 if dst is not None:dst.update(where='ground',coord=key(),site=site)
 if not intake:
  intake=c['filter_intake']={'volume':0.,'ready_at':s['time']+action_hours(h)}
 intake['volume']=min(FILTER_INTAKE_CAPACITY,stored+amount)
 print('倒入净水器',round(amount,2),'单位；净水会随时间流到地块',site,'下的接水容器')

def liquid_tick(h,weather,start):
 for v in vessels().values():
  if v['where']=='bag':continue
  c=s['camps'].get(v['coord'],{})
  if v['where']=='ground' and v['item'] not in PORTABLE_BIDONS and weather!='晴' and not covered_site(c,v.get('site')) and not (v.get('site') is not None and v['site']==filter_site(c)) and not v['ingredient'] and v['quality'] in (None,'water'):
   put_water(v,'water',h*(20 if weather=='暴雨' else 10))
  if v['where']=='fire' and v['volume']>0:
   active=max(0,min(h,c.get('fire_until',0)-start))
   if weather!='晴' and not fire_sheltered(c):active=0
   if active<=0:continue
   if v['quality']!='water' or (v['ingredient'] and not v['ready']):
    v['progress']+=active
    if v['progress']>=.25:
     if v['quality']!='water':v['quality']='water';v['progress']=0.;print('一份水已煮沸')
     elif v['ingredient']:v['ready']=True;print('汤已煮好',v['ingredient'])
def poison_bite(kind):
 limb=rng().choice(LIMBS[2:]);s['wounds'].append({'limb':limb,'type':'venom','venom_left':3 if kind=='snake' else 1.5});s['fever']+=3 if kind=='snake' else 1.5;s['stats']['health']-=8 if kind=='snake' else 3;print(('蛇' if kind=='snake' else {'spider':'蜘蛛','scorpion':'蝎子'}.get(kind,kind))+'咬伤/蜇伤 '+limb+'；护甲无法阻挡毒伤')
def local_poison():
 q=s.get('poison_threat');return q if q and q['coord']==key() else None
# v0.16: seeded seasons and smoke exposure, measured in game hours.
def season_at(hour):
 rr=random.Random(f"{s['seed']}:seasons")
 end=20*24; phase='rainy'
 while hour>=end:
  phase='dry' if phase=='rainy' else 'rainy'
  end+=rr.randint(15,30)*24
 return phase,end

def weather_at(hour):
 phase,end=season_at(hour)
 if phase=='dry':return '晴'
 rr=random.Random(f"{s['seed']}:weather:{int(hour//6)}")
 return rr.choice(['晴','晴','雨','暴雨'] if end-hour>48 else ['晴','晴','晴','雨'])

def smoke_tick(c,coord,start,h,active):
 old=c.get('smoke_exposure',0.)
 # Smoke is a persistent camp attribute, not an extra encounter per command.
 new=min(72.,max(0.,old+active-(h-active)*.5));c['smoke_exposure']=new
 if not difficulty()['tribes'] or not active or c.get('raid_pending') or start<c.get('raid_cooldown',0):return
 rate=.003+max(0,(old+new)/2-2)*.004
 rr=random.Random(f"{s['seed']}:{coord}:{start:.6f}:smoke")
 if rr.random()<1-math.exp(-rate*active):
  c['raid_pending']=True;c['raid_cooldown']=start+h+24
  if coord==key():print('营地的烟雾似乎引来了野人。')

SMOKE_TRAPS=('bow_trap','spike_trap')
AWAY_RAID_TARGETS=('palisade','bamboo_palisade','gate','bamboo_gate','fence','bamboo_fence','mud_wall','wall',
                   'chest','collector','bamboo_collector','bed','log_bed','banana_bed','bamboo_bed','fire','campfire')

def consume_smoke_defense(c):
 ready=c.get('ready_traps',{})
 defense=next((b for b in SMOKE_TRAPS if ready.get(b) and c.get(b)),None)
 if defense:
  ready.pop(defense);c.get('armed',{}).pop(defense,None)
 return defense

def resolve_away_raid(c,coord,end):
 if coord==key() or not difficulty()['tribes'] or not c.get('raid_pending'):return
 c['raid_pending']=False
 c['raid_cooldown']=max(c.get('raid_cooldown',0),end+24)
 report=c.setdefault('away_raid_report',{})
 if consume_smoke_defense(c):
  report['blocked']=report.get('blocked',0)+1;return
 # Remove one actual structure, leaving a trace for the return trip.
 target=next((b for b in AWAY_RAID_TARGETS if c.get(b) and (b not in GATES or not c.get('gate_open'))),None)
 if not target:return
 sites=c.get('sites',[])
 site=next((j for j,q in enumerate(sites) if target in q['buildings']),None)
 if site is not None:sites[site]['buildings'].remove(target)
 if not any(target in q['buildings'] for q in sites):
  c.pop(target,None)
  if target in GATES:c.pop('gate_open',None)
  for item,vals in bins(c).pop(target,{}).items():c.setdefault('ground',{}).setdefault(item,[]).extend(vals)
  if target in ('collector','bamboo_collector') and not has_facility(c,'collector'):c.pop('rain',None)
 if target in FIRES and not any(c.get(b) for b in FIRES):
  stop_fire(c);c.pop('food_slots',None)
  for v in vessels().values():
   if v.get('coord')==coord and v.get('where')=='fire':v.update(where='ground',site=site)
 damage=report.setdefault('destroyed',{})
 damage[target]=damage.get(target,0)+1

def reveal_raid():
 c=camp()
 report=c.pop('away_raid_report',{})
 if report.get('blocked'):print('离营期间，防御陷阱挡住了循烟袭击',report['blocked'],'次；检查并重新布设。')
 for b,n in report.get('destroyed',{}).items():
  print('离营期间，循烟而来的野人破坏了',b,'×',n)
 if difficulty()['tribes'] and c.get('raid_pending') and not s['enemy']:
  c['raid_pending']=False
  if consume_smoke_defense(c):
   print('防御陷阱挡住了循烟而来的野人，重新布设后可再用。');return
  s['enemy']='native';print('野人循着烟雾发现营地！必须 fight 或 flee。')

def seasonal_water():
 if cell(s['x'],s['y'])!='river':return False
 # Only a minority of generated river tiles represent seasonal pools.
 return season_at(s['time'])[0]!='dry' or random.Random(f"{s['seed']}:{key()}:seasonal_pool").random()>=.20

def water_quality():
 if not seasonal_water():return None
 return 'dirty_water' if random.Random(f"{s['seed']}:{key()}:water").random()<.65 else 'unsafe_water'
def water_infection(k):
 if k=='dirty_water':s['parasites']+=2
 elif k=='unsafe_water' and rng().random()<.45:s['parasites']+=1

def pay(d):
 if not all(has(i,n) for i,n in d.items()):die('材料不足 '+str(d))
 for i,n in d.items():take(i,n)
# Persistent native encounters; one player action and one surviving enemy response per round.
NATIVE_HP=100
NATIVE_ROUND_HOURS=1/6
NATIVE_BLEED_RATE=20
JAGUAR_HP=90
JAGUAR_RETREAT_HP=30
WEAPON_DAMAGE={'weak_spear':24,'spear':38,'stone_spear':42,'bone_spear':44,'bamboo_spear':30,'four_pronged_spear':25,'tribal_spear':48,'bow':40,'bamboo_bow':40,'tribal_bow':45,'tribal_axe':40}
def native_state():
 if s.get('enemy')!='native':return None
 n=s.get('native_active')
 if not n:
  n={'hp':NATIVE_HP,'bleeding':False,'round':0,'coord':key(),'weapon':rng().choice(['tribal_spear','tribal_bow','tribal_axe']),'arrows':[]}
  s['native_active']=n
 return n
def require_bow_energy():
 if s['stats']['energy']<BOW_MIN_ENERGY:die(f'精力不足，拉不开弓（至少 {BOW_MIN_ENERGY} 点）；请换武器')

COMBAT_AXES={'stone_axe':(.50,25),'axe':(.50,25)}
def combat_hit(w):
 return COMBAT_AXES[w][0] if w in COMBAT_AXES else WEAPONS[w][0]
def combat_damage(w):
 return COMBAT_AXES[w][1] if w in COMBAT_AXES else WEAPON_DAMAGE.get(w,10)

def available_weapons(combat=False):
 can_shoot=has('arrow') and s['stats']['energy']>=BOW_MIN_ENERGY
 return [weapon for weapon in (list(WEAPONS)+list(COMBAT_AXES) if combat else WEAPONS) if has(weapon) and (weapon not in BOWS or can_shoot)]

def shoot_arrow():
 require_bow_energy()
 vals=s['bag'].get('arrow',[])
 if not vals:die('缺少箭')
 j=max(range(len(vals)),key=lambda k:decode_dur(vals[k]));v=vals.pop(j);d=decode_dur(v)-1
 if d<=0:print('箭损坏');return None
 return encode_dur(d)
HUNT_FLEE={5:0.,4:.70,3:.90,2:1.,1:1.}
# Tunable game-balance defaults: headshot is conditional on a successful hit.
HUNT_HIT={5:.45,4:.60,3:.75,2:.88,1:.95}
HUNT_HEADSHOT={5:.10,4:.15,3:.22,2:.30,1:.40}
HUNT_SPECIES={'turtle':'乌龟','capybara':'水豚','tapir':'貘','peccary':'西猯','small_armadillo':'小犰狳','large_armadillo':'大犰狳'}
HUNT_ARMORED={'small_armadillo','large_armadillo'}
CARCASSES['turtle']={'turtle_shell':1,'turtle_meat':1}
HUNT_HP=100
HUNT_RUN=5
HUNT_BLEED={bow:(40 if bow=='tribal_bow' else 30) for bow in BOWS}

def hunt_state():
 prey=s.get('hunt_active')
 return prey if prey and prey['coord']==key() else None

def show_hunt(prey):
 distance=prey['distance']
 name=f"{HUNT_SPECIES[prey['species']]}（{prey['species']}）"
 if 'fallen_at' in prey:
  print(f'猎物：{name} 已倒下，距 {distance} 格；用 hunt track 走过去。');return
 if prey.get('bleed'):
  print(f"猎物：{name} 受伤逃跑，距 {distance} 格，剩余生命 {prey['hp']}；用 hunt track 追踪。");return
 if prey['species']=='turtle':
  print(f'猎物：{name}，距 {distance} 格；不会逃跑，可靠近用 hunt knife。');return
 print(f'猎物：{name}，距 {distance} 格', '；受惊停住' if prey['stopped'] else '')
 if prey['species'] in HUNT_ARMORED:
  effect='缩起后箭无法伤到' if prey['stopped'] else f'命中后遇到露出弱点 {HUNT_HEADSHOT[distance]:.0%}，否则挡箭停住'
 else:effect=f'命中后爆头 {HUNT_HEADSHOT[distance]:.0%}'
 flee=0. if prey['stopped'] else HUNT_FLEE[max(1,distance-1)]
 print(f'此距离弓箭命中 {HUNT_HIT[distance]:.0%}；{effect}；靠近一格逃跑 {flee:.0%}')

def finish_hunt(prey):
 species=prey['species']
 camp().setdefault('carcasses',[]).append({'species':species,'expires':prey.get('fallen_at',s['time'])+20})
 s.pop('hunt_active',None)
 print(f'{HUNT_SPECIES[species]}已倒下，使用 butcher {species} 采收。')

def hunt_escape_round():
 prey=hunt_state()
 if not prey or not prey.get('bleed') or 'fallen_at' in prey:return
 prey['distance']+=HUNT_RUN
 old_hp=prey['hp'];prey['hp']=max(0,old_hp-prey['bleed'])
 print(f"猎物逃跑 {HUNT_RUN} 格；本回合流血 {prey['bleed']}，生命 {old_hp} → {prey['hp']}。")
 if prey['hp']==0:
  prey['fallen_at']=s['time']
  print(f"猎物倒下，距 {prey['distance']} 格；追到位置后才能采收。")

def hunt_action(args,r):
 action=args[0] if args else 'scout'
 valid={'scout','turtle','status','approach','shoot','axe','knife','track','leave'}
 if action not in valid or len(args)>(2 if action in ('shoot','axe') else 1):
  die('hunt [scout/turtle/status/approach/shoot [BOW]/axe [AXE]/knife/track/leave]')
 prey=hunt_state()
 if action in ('scout','turtle'):
  if prey:
   show_hunt(prey);raise SystemExit
  name,node=resource_take('turtle' if action=='turtle' else 'game')
  species='turtle' if action=='turtle' else r.choice(['capybara','tapir','peccary','armadillo'])
  if species=='armadillo':species=armadillo_species(r)
  prey={'coord':key(),'species':species,'distance':5,'stopped':False,'axe_hits':0}
  resource_mark(name,node);s['hunt_active']=prey
  print('在五格外发现猎物。');show_hunt(prey);return .5
 if not prey:die('当前没有追踪的猎物；先用 hunt 观察')
 if action=='status':show_hunt(prey);raise SystemExit
 if action=='leave':
  s.pop('hunt_active',None);print('放弃追踪');return .1
 distance=prey['distance']
 pursuit=prey.get('bleed') or 'fallen_at' in prey
 if action=='track' or (pursuit and action=='approach'):
  if not pursuit:die('猎物没留下血迹；可以用 hunt approach 靠近')
  steps=min(distance,HUNT_RUN);prey['distance']-=steps;print(f'沿血迹追了 {steps} 格。')
  if 'fallen_at' in prey and prey['distance']==0:finish_hunt(prey)
  return .5
 if pursuit:die('先用 hunt track 追踪，倒下后还要走到所在位置')
 if action=='approach':
  if distance<=1:die('已在近处，不能再靠近')
  distance-=1;prey['distance']=distance
  if prey['species']!='turtle' and not prey['stopped'] and r.random()<HUNT_FLEE[distance]:
   s.pop('hunt_active',None);print(f'靠近到 {distance} 格时，猎物受惊逃出视野。')
  else:show_hunt(prey)
  return .5
 if action=='knife':
  if prey['species']!='turtle' or distance!=1:die('需要来到乌龟的一格内')
  tool_use([({'stone_blade'},1)],'stone_blade');finish_hunt(prey);return .5
 if prey['species']=='turtle':die('乌龟需要靠近后用 hunt knife')
 chosen=args[1] if len(args)>1 else None
 if action=='axe':
  if not prey['stopped'] or distance!=1:die('只可在一格内用斧头处理受惊停住的犰狳')
  tool_use([(AXES,1)],chosen)
  prey['axe_hits']+=1
  if prey['axe_hits']>=2:finish_hunt(prey)
  else:print('第一下命中；犰狳还停在原地。')
  return .5
 bows=[k for k in available_weapons() if k in BOWS]
 if chosen and chosen not in bows:die('没有可用的指定弓；检查弓、箭和精力')
 if not bows:die('需要可用的弓、箭和足够精力')
 bow=chosen or max(bows,key=lambda k:WEAPONS[k][0])
 arrow=shoot_arrow()
 if arrow is not None:ground().setdefault('arrow',[]).append(arrow)
 wear(bow,1)
 if r.random()>=HUNT_HIT[distance]:
  print('射偏了，没命中。');return .75
 armored=prey['species'] in HUNT_ARMORED
 if armored and (prey['stopped'] or r.random()>=HUNT_HEADSHOT[distance]):
  prey['stopped']=True;print('箭被甲挡住，犰狳受惊停住了。');show_hunt(prey);return .75
 if armored or r.random()<HUNT_HEADSHOT[distance]:
  prey['fallen_at']=s['time']+action_hours(.75)
  print(('命中犰狳露出的弱点' if armored else '一箭爆头')+'，猎物就地倒下；用 hunt track 过去采收。');return .75
 prey['hp']=HUNT_HP;prey['bleed']=HUNT_BLEED[bow]
 print('击中身体，猎物开始逃跑。');return .75

def native_death(n,coord,when):
 c0=s['camps'].setdefault(coord,{})
 c0.setdefault('carcasses',[]).append({'species':'native','expires':when+20})
 g=c0.setdefault('ground',{});g.setdefault(n['weapon'],[]).append(encode_dur(100))
 if n['arrows']:g.setdefault('arrow',[]).extend(n['arrows'])
 print('野人死亡；尸体与战利品留在',coord)
def native_bleed_tick(start,end):
 n=s.get('native_active')
 if s.get('enemy')=='native' and n and n['bleeding']:
  n['hp']=max(0,n['hp']-NATIVE_BLEED_RATE*(end-start))
  if n['hp']<=1e-8:
   native_death(n,n['coord'],end);s['enemy']=None;s.pop('native_active',None)
 for coord,c0 in s['camps'].items():
  for n in c0.get('wounded_natives',[])[:]:
   if n['bleeding']:
    prev=n['hp'];n['hp']=max(0,prev-NATIVE_BLEED_RATE*(end-start))
    if n['hp']<=1e-8:
     native_death(n,coord,start+prev/NATIVE_BLEED_RATE);c0['wounded_natives'].remove(n)
def resume_native():
 if not s['enemy'] and difficulty()['tribes'] and camp().get('wounded_natives'):
  n=camp()['wounded_natives'].pop(0);s['native_active']=n;s['enemy']='native';print('再次遭遇尚未死亡的野人')
def native_round(cmd,choice):
 n=native_state();rr=rng();n['round']+=1
 if cmd=='fight':
  available=available_weapons(combat=True)
  if choice in BOWS and has(choice):require_bow_energy()
  if choice and choice!='fist' and choice not in available:die('指定武器不可用')
  w=None if choice=='fist' else choice or max(available,key=combat_hit,default=None)
  hit=rr.random()<(combat_hit(w) if w else .35)
  if w in BOWS:
   v=shoot_arrow()
   if v is not None:
    if hit:n['arrows'].append(v)
    else:ground().setdefault('arrow',[]).append(v)
  if hit:
   if w:wear(w,1)
   n['hp']=max(0,n['hp']-combat_damage(w));n['bleeding']=n['bleeding'] or w is not None
   print('命中；野人生命',round(n['hp'],1))
  else:print('攻击落空')
  if n['hp']<=1e-8:
   native_death(n,key(),s['time']);s['enemy']=None;s.pop('native_active',None)
  else:
   if rr.random()<.65:armor_hit(rr.choice(LIMBS),'bleed',10);print('野人反击命中')
   else:print('野人反击落空')
 else:
  dirs={'N':(0,-1),'S':(0,1),'E':(-1,0),'W':(1,0)}
  if choice.upper() not in dirs:die('逃跑方向：flee N/S/E/W')
  x,y,route=route_for_move(choice.upper(),'run',fleeing=True)
  if rr.random()<.45:armor_hit(rr.choice(LIMBS),'bleed',8);print('撤离时被反击')
  # Enemy stays at the original location, never voluntarily flees.
  c0=camp();targets=[k for k in BUILD if c0.get(k)]
  if targets:
   destroyed=next((k for k in ('palisade','bamboo_palisade','gate','bamboo_gate','fence','bamboo_fence','mud_wall','wall') if k in targets and (k not in GATES or not c0.get('gate_open'))),rr.choice(targets));c0.pop(destroyed)
   if destroyed in GATES:c0.pop('gate_open',None)
   if destroyed in ('filter','bamboo_filter') and not has_facility(c0,'filter'):c0.pop('filter_intake',None)
   for item,vals in bins(c0).pop(destroyed,{}).items():ground().setdefault(item,[]).extend(vals)
   for q in c0.get('sites',[]):
    if destroyed in q['buildings']:q['buildings'].remove(destroyed)
   print('野人破坏了',destroyed)
  c0.setdefault('wounded_natives',[]).append(n);s.pop('native_active',None);s['enemy']=None
  remember_route(x,y,route)
  s['x'],s['y']=x,y;s.pop('player_site',None);s.pop('poison_threat',None)
  if key() not in s['seen']:s['seen'].append(key())
  discover();print('撤离至',key(),'野人留在',n['coord'])
  return (NATIVE_ROUND_HOURS+travel_hours(s['x'],s['y'],'run')*ROUTE_TIME[route])/ACTION_TIME_FACTOR
 return NATIVE_ROUND_HOURS/ACTION_TIME_FACTOR
def jaguar_round(cmd,choice):
 if cmd=='flee':die('美洲豹比你快，无法撤离；使用 fight [武器] 迎战')
 if choice in BOWS and has(choice):require_bow_energy()
 available=available_weapons(combat=True)
 if choice and choice!='fist' and choice not in available:die('指定武器不可用')
 weapon=None if choice=='fist' else choice or max(available,key=combat_hit,default=None)
 hit=r.random()<(combat_hit(weapon) if weapon else .15)
 if weapon in BOWS:
  arrow=shoot_arrow()
  if arrow is not None:ground().setdefault('arrow',[]).append(arrow)
 hp=s.get('jaguar_hp',JAGUAR_HP)
 if hit:
  if weapon:wear(weapon,1)
  damage=combat_damage(weapon)
  if weapon in BOWS:headshot_chance=.25
  elif weapon and 'spear' in weapon:headshot_chance=.15
  elif weapon:headshot_chance=.10
  else:headshot_chance=.05
  headshot=r.random()<headshot_chance
  damage*=2 if headshot else 1
  hp=max(0,hp-damage)
  print('头部暴击' if headshot else '命中',f'造成 {damage} 点伤害；美洲豹生命 {hp}')
 else:print('攻击落空')
 if hp==0:
  c.setdefault('carcasses',[]).append({'species':'jaguar','expires':s['time']+20})
  print('击杀美洲豹；使用 butcher jaguar 采收')
 elif hp<=JAGUAR_RETREAT_HP:print('美洲豹受伤逃走了')
 else:
  s['jaguar_hp']=hp
  if r.random()<.6:armor_hit(r.choice(LIMBS),'bleed',10);print('美洲豹反击命中')
  else:print('美洲豹反击落空')
  return 2
 s['enemy']=None
 s.pop('jaguar_hp',None)
 return 2

def status():
 minute=round(s['time']*60)
 print('难度:',s.get('difficulty','welcome'));print(f"第{minute//1440+1}天 {minute%1440//60:02d}:{minute%60:02d} | {'旱季' if season_at(s['time'])[0]=='dry' else '雨季'} {s['weather']} | {key()} {cell(s['x'],s['y'])}")
 print(' '.join(f'{k}:{round(v)}' for k,v in s['stats'].items()),f"负重:{weight():.1f}/50 | 异常:{len(s['wounds'])} | 寄生虫:{s['parasites']} | 发热:{s['fever']:.1f} | 污垢:{s['dirt']}")
 if 0<s['stats']['health'] and round(s['stats']['health'])==0:
  print('提示：生命显示 0 是四舍五入，实际仍大于 0，尚未死亡。')
 print('生命上限:',round(sum(s['stats'][k] for k in ('carb','fat','protein','water'))/4,1),'食物中毒:',round(s.get('food_poison',0),1))
 if s.get('enemy')=='native':
  n=native_state();print('野人：生命',round(n['hp'],1),'/',NATIVE_HP,'回合',n['round'],'流血',n['bleeding'])
 if s.get('enemy')=='jaguar':print('美洲豹：生命',s.get('jaguar_hp',JAGUAR_HP),'/',JAGUAR_HP,'；使用 fight 迎战')
 if hunt_state():show_hunt(hunt_state())
 if local_poison():print('危险预警:',local_poison()['kind'],'仍在附近；avoid 或 move 离开')
 print('手持:',{k:len(v) for k,v in hands().items() if v},'泥巴:',bool(s.get('carried_mud')))
 print('营地:',{k:v for k,v in camp().items() if k not in ('stock','sites','ground','storage_bins')},'| 行动: help / look / gather / move / craft / build / eat / drink / sleep / inspect')
DIFFICULTIES={
 'tourist':dict(nutrition=0,sanity=False,tribes=False,predators=False,environment=False,permadeath=False),
 'walk':dict(nutrition=.5,sanity=False,tribes=False,predators=False,environment=True,permadeath=False),
 'welcome':dict(nutrition=1,sanity=True,tribes=True,predators=True,environment=True,permadeath=False),
 'king':dict(nutrition=1.5,sanity=True,tribes=True,predators=True,environment=True,permadeath=False),
 'green_hell':dict(nutrition=1.5,sanity=True,tribes=True,predators=True,environment=True,permadeath=True)}
def difficulty():return s.get('difficulty_settings',DIFFICULTIES['welcome'])
SANITY_DRAIN={'leech':.5,'worm':2,'rash':.75,'infection':.5}
SANITY_FOOD={'cooked_meat':5,'cooked_fish':5,'dried_meat':3,'honey':5,'canned_food':2,'raw_meat':-5,'capybara_meat':-5,'tapir_meat':-5,'peccary_meat':-5,'fish':-3,'fish_fillet':-3,'spoiled':-5}
SANITY_FOOD.update({'honey':10,'monstera_fruit':3,'brazil_nut':2,'brazil_kernel':2,'cooked_coconut_flesh':2,'smoked_meat':4})
for meat in MEAT_TYPES:
 for method,value in PREP_SANITY.items():SANITY_FOOD[method+'_'+meat]=value
SANITY_FOOD.update({item:-5 for item in INSECT_BAIT})
SANITY_FOOD.update({'cooked_'+item:-2 for item in INSECT_BAIT})
SANITY_FOOD.update({'turtle_meat':-5,'human_meat':-40,'cooked_human_meat':-35,'smoked_human_meat':-35,'dried_human_meat':-35})
def exposure(hours):
 if not difficulty()['environment']:return
 biome=cell(s['x'],s['y']);rain=s['weather']!='晴'
 rate={'forest':.12,'grove':.10,'river':.22,'ridge':.035}[biome]*(1.5 if rain else 1)
 rr=random.Random(f"{s['seed']}:{s['turn']}:leeches")
 if rr.random()<1-math.exp(-rate*action_hours(hours)):
  limb=rr.choice(LIMBS);n=rr.randint(1,3)
  s['wounds'].extend({'limb':limb,'type':'leech'} for _ in range(n));print('皮肤有异样，请检查四肢。')
ACTION_TIME_FACTOR=.2
GRID_METERS=100
TRAVEL_SPEED={'careful':320,'normal':400,'run':400/.75}
TERRAIN_FACTOR={'forest':1.2,'grove':1,'river':1.3,'ridge':1.5}
DIRECTIONS={'N':(0,-1),'S':(0,1),'E':(-1,0),'W':(1,0)}
# Each escarpment has open routes around both ends and marked crossings inside it.
# The key is the smaller W coordinate shared by the two sides.
ESCARPMENTS={
 37:(19,27,23,26),
 41:(21,30,24,28),
 45:(20,28,23,27),
 48:(24,32,27,30),
 51:(17,25,20,23),
}
ROUTE_NAMES={'trail':'林路','cliff':'峭壁','bridge':'独木桥','uphill':'上坡','downhill':'下坡'}
ROUTE_TIME={'trail':1,'bridge':1.6,'uphill':1.7,'downhill':1.3}

def terrain_exit(x,y,direction):
 dx,dy=DIRECTIONS[direction]
 nx,ny=x+dx,y+dy
 if not (25<=nx<=53 and 16<=ny<=33):return None
 kind='trail'
 if dx and min(x,nx) in ESCARPMENTS:
  first,last,bridge,slope=ESCARPMENTS[min(x,nx)]
  if first<=y<=last:
   kind='bridge' if y==bridge else ('uphill' if dx>0 else 'downhill') if y==slope else 'cliff'
 elif dy and cell(x,y)!=cell(nx,ny) and 'ridge' in (cell(x,y),cell(nx,ny)):
  kind='uphill' if cell(nx,ny)=='ridge' else 'downhill'
 return nx,ny,kind

def route_for_move(direction,pace,index=None,fleeing=False):
 if direction not in DIRECTIONS:die('方向错误，使用 N/S/E/W')
 route=terrain_exit(s['x'],s['y'],direction)
 if not route:die('地图边界')
 x,y,kind=route
 if kind=='cliff':die(f'{direction} 是峭壁，无法直走；沿边寻找坡道或独木桥')
 if fleeing and kind=='bridge':die('独木桥太窄，奔逃时无法通过；另找出口')
 if not fleeing and kind!='trail':
  slot=next(j for j,q in enumerate(local_sites()) if q.get('exit_direction')==direction)
  if str(slot)!=index:die(f'{direction} 是{ROUTE_NAMES[kind]}，用 move {direction} careful {slot} 通过')
  if pace=='run' or (kind=='bridge' and pace!='careful'):die('坡道不能奔跑；独木桥须谨慎通行')
 return x,y,kind

def remember_route(x,y,kind):
 if kind=='trail':return
 label=f'{key()} → {x},{y}'
 s.setdefault('known_routes',{})[label]=ROUTE_NAMES[kind]

def show_routes():
 for direction in DIRECTIONS:
  route=terrain_exit(s['x'],s['y'],direction)
  if not route:continue
  _,_,kind=route
  if kind=='trail':print(direction,ROUTE_NAMES[kind]);continue
  slot=next(j for j,q in enumerate(local_sites()) if q.get('exit_direction')==direction)
  print(direction,ROUTE_NAMES[kind],f'{slot} 号地块')

def show_visible():
 hour=s['time']%24
 fire=camp().get('fire_until',0)>s['time']
 torch=s.get('torch_until',0)>s['time'] or any(q.get('torch_until',0)>s['time'] for q in local_sites() if set(q['buildings'])&{'torch_holder','torch_stand'})
 radius=3 if torch or fire or (6<=hour<18 and s['weather']!='暴雨') else 1
 origin=(s['x'],s['y']);visible={origin};frontier=[origin]
 for _ in range(radius):
  following=[]
  for x,y in frontier:
   for direction in DIRECTIONS:
    route=terrain_exit(x,y,direction)
    if route and route[2]!='cliff' and route[:2] not in visible:
     visible.add(route[:2]);following.append(route[:2])
  frontier=following
 print('当前视野',radius,'格；可见地形:',{f'{x},{y}':cell(x,y) for x,y in sorted(visible)})

def travel_hours(x,y,pace):
 return GRID_METERS/TRAVEL_SPEED[pace]*TERRAIN_FACTOR[cell(x,y)]*(1+max(0,weight()-50)/15)
def action_hours(h):
 return h if a.action in ('sleep','wait','dry','cook_slot','move') else h*ACTION_TIME_FACTOR
def tick(h,effort=1):
 h=action_hours(h)
 start=s['time']
 q=local_poison()
 if q and q['turn']<s['turn'] and a.action not in ('avoid','move','flee','strike_hazard'):
  if q['kind']=='snake':
   for _ in range(min(3,max(1,math.ceil(h/.5)))):poison_bite('snake')
  elif not q.get('bitten'):poison_bite(q['kind']);q['bitten']=True
 if s['weather'] in ('雨','暴雨') and not covered_site(camp(),s.get('player_site')):s['dirt']=max(0,s['dirt']-h*(1 if s['weather']=='雨' else 2))
 t=s['stats']; s['time']+=h;s['turn']+=1
 hunt_escape_round()
 for k,r in [('carb',4/3),('fat',1),('protein',1),('water',2.4)]:t[k]-=difficulty()['nutrition']*h*r*(.7+.3*effort+(s['parasites']*.18 if k!='water' else 0))
 t['energy']-=h*(1.8*effort+s['fever']*.2+s['parasites']*.3)
 s['awake_hours']=s.get('awake_hours',0)+(0 if a.action=='sleep' else h)
 if s['awake_hours']>=24:s['insomnia']=min(5,1+int((s['awake_hours']-24)//8))
 loss=h*(.2+sum(SANITY_DRAIN.get(w['type'],0) for w in s['wounds'])+.5*s['parasites']+.2*s['fever']+.5*s.get('insomnia',0))*(1.5 if s.get('difficulty') in ('king','green_hell') else 1)
 t['sanity']-=loss
 t['energy']-=h*.5*s.get('insomnia',0)
 if not difficulty()['environment']:s['wounds']=[];s['parasites']=0;s['fever']=0;s['food_poison']=0;t['health']=100;t['energy']=100
 if not difficulty()['nutrition']:t.update(dict.fromkeys(('carb','fat','protein','water'),100))
 # v0.23: nutrition ratios and illness effects; rates are adaptation values.
 poison=max(0,s.get('food_poison',0));elapsed=min(poison,h*(2 if a.action=='sleep' else 1))
 if poison and difficulty()['nutrition']:
  episodes=math.ceil(poison)-math.ceil(poison-elapsed)
  if episodes:
   for k in ('carb','fat','protein','water'):t[k]-=5*episodes*difficulty()['nutrition']
   print('食物中毒：呕吐',episodes,'次')
 s['food_poison']=max(0,poison-elapsed)
 wounds=[w['type'] for w in s['wounds']]
 for w in s['wounds']:
  if w['type']=='bleed' and s['dirt']>=3 and rng().random()<.15*h:w['type']='infection'
 if 'infection' in wounds:s['fever']=max(1,s['fever'])
 if difficulty()['nutrition']:t['water']-=h*.4*s['fever']*difficulty()['nutrition']
 s['fever']=max(0,s['fever']-h*.08)
 for k in t:
  if k!='sanity':t[k]=max(0,min(100,t[k]))
 cap=sum(t[k] for k in ('carb','fat','protein','water'))/4
 if t['health']>0:
  damage=sum({'bleed':2,'venom':3,'infection':2}.get(w,0) for w in wounds)
  if t['water']==0:damage+=3
  rate=-damage if damage else (0 if a.action=='sleep' else 2)
  t['health']+=h*rate
 for w in s['wounds'][:]:
  if w['type']=='venom':
   w['venom_left']=w.get('venom_left',3)-h*.5
   if w['venom_left']<=0:s['wounds'].remove(w);print('毒素自然代谢完成。')
 t['health']=max(0,min(cap,t['health']))
 if t['energy']<=0 and a.action!='sleep' and t['health']>0:t['energy']=25;s['time']+=3;s['awake_hours']=0;s['dirt']=min(5,s['dirt']+2);s['wounds'].append({'limb':rng().choice(LIMBS),'type':'worm'});print('昏倒，醒来发现异常。')
 end=s['time'];pos=start;fire_hours=0
 while pos<end-1e-8:
  boundary=min(end,(math.floor(pos/6)+1)*6)
  s['weather']=weather_at(pos) if pos==0 or int(pos//6)!=int(start//6) or season_at(pos)[0]=='dry' else s['weather']
  s['time']=boundary;fire_hours+=world_step(boundary-pos,pos);pos=boundary
 s['time']=end
 if int(end//6)!=int(start//6):s['weather']=weather_at(end)
 if a.action not in ('move','hunt','fish','gather','fight','flee','swim'):
  t['sanity']+=min(h,fire_hours)*1.5
 t['sanity']=max(0,min(100,t['sanity']))
 if difficulty()['sanity'] and t['sanity']<40:print('似乎听见远处有人低语。')
 if difficulty()['sanity'] and t['sanity']<20 and not s['enemy'] and s['time']>=s.get('phantom_cooldown_until',0) and a.action not in ('fight','flee','sleep'):
  rr=random.Random(f"{s['seed']}:{s['turn']}:hallucination")
  if rr.random()<1-math.exp(-h*(.8 if t['sanity']<=0 else .25)):
   s['enemy']='phantom';print('一个人影突然逼近！必须 fight 或 flee。')
 if difficulty()['sanity'] and t['sanity']<=0:print('视野昏暗，难以分辨真实与幻象。')
 if not difficulty()['sanity']:t['sanity']=100
 native_bleed_tick(start,end)
 if a.action in ('move','flee'):resume_native()
 reveal_raid()
 decay_stock(s['bag'])
 if s.get('enemy')=='native':native_state()
 if t['health']<=0:s['dead']=True;print('死亡，存档终结。')
def stop_fire(c,burned_out=False):
 burned=c.pop('fire_burned_hours',0)
 c['fire_until']=0
 if burned_out or burned>=4:c['embers']={'ash':1,'charcoal':2}
 elif burned>=1:c['embers']={'ash':1}

def world_step(h,start):
 local_fire_hours=0
 travel_animal_tick(h)
 liquid_tick(h,s['weather'],start)
 for coord,c in s['camps'].items():
  if s['weather']!='晴' and not fire_sheltered(c) and c.get('fire_until',0)>start:stop_fire(c)
  active=max(0,min(h,c.get('fire_until',0)-start))
  if active:c['fire_burned_hours']=c.get('fire_burned_hours',0)+active
  if coord==key():local_fire_hours=active
  smoke_tick(c,coord,start,h,active)
  for q in c.get('sites',[]):
   if q.get('regrow') and not q['buildings'] and not q.get('project') and s['time']>=q['regrow_at']:
    q['terrain']=q.pop('regrow');q.pop('regrow_at');q.pop('larva_ready_at',None)
  if s['time']-h<c.get('fire_until',0)<=s['time']:stop_fire(c,burned_out=True)
  if has_facility(c,'collector'):c['rain']=min(8,c.get('rain',0)+h*(1 if s['weather']!='晴' else .15))
  if c.get('mud_shower') and s['weather']!='晴':c['shower']=min(100,c.get('shower',0)+h*10)
  if c.get('mud_mixer') and s['weather']!='晴' and not sheltered(c,'mud_mixer'):c['mixwater']=min(160,c.get('mixwater',0)+h*20)
  if c.get('mud_filter') and s['weather']!='晴':c['cleanwater']=min(8,c.get('cleanwater',0)+h*.5)
  filter_tick(c,coord,start,h)
  decay_stock(c.get('ground',{}))
  for site in c.get('sites',[]):decay_stock(site.get('objects',{}))
  for stock in c.get('storage_bins',{}).values():decay_stock(stock)
  for job in c.get('jobs',[]):
   if job['kind']=='dry' and s['weather']!='晴' and not sheltered(c,'dryer'):continue
   if job['kind']=='smoke' and not active:continue
   if job['left']>0:
    job['left']=max(0,job['left']-(active if job['kind']=='smoke' else h))
    if job['left']==0:job['finished_at']=s['time']
  if active:
   for slot in c.get('food_slots',[]):slot['left']=max(0,slot['left']-active)
  for trap in TRAPS:
   if c.get(trap) and trap in c.get('armed',{}) and s['time']>=c['armed'][trap]:c.setdefault('ready_traps',{})[trap]=True
  resolve_away_raid(c,coord,s['time'])
  farm_tick(c,h)
  animal_tick(c,h,coord)
  if c.get('live_capture') and not live_capture(c):
   z=c.pop('live_capture')
   if coord==key():print('来不及了，待处理的动物挣脱逃走：',animal_label(z))
  if c.get('queen'):c['honey']=min(5,c.get('honey',0)+h/4)
 return local_fire_hours
def hazard(pace='normal'):
 r=rng();p=r.random();d=difficulty()
 if not local_poison() and .07<=p<.10 and d['environment']:
  kind=r.choice(['snake','spider','scorpion'] if cell(s['x'],s['y'])=='ridge' else ['snake','snake','spider']);q={'kind':kind,'coord':key(),'turn':s['turn'],'bitten':False};s['poison_threat']=q
  print('附近传来'+{'snake':'响尾蛇嘶嘶声','spider':'蜘蛛窸窣声','scorpion':'蝎子摩擦声'}[kind]+'！可 avoid 或 move 撤离。')
  chance={'careful':.15,'normal':.55,'run':.9}.get(pace,.55)
  if r.random()<chance:poison_bite(kind);q['bitten']=True
 elif .10<=p<(.19 if s.get('difficulty') in ('king','green_hell') else .16):
  enemies=(['jaguar','anteater'] if d['predators'] else [])+(['native'] if d['tribes'] else [])
  if enemies:
   s['enemy']=r.choice(enemies)
   if s['enemy']=='jaguar':print('遭遇美洲豹！无法撤离，使用 fight [武器] 迎战。')
   else:print('遭遇',s['enemy'],'必须 fight 或 flee。')
if a.action=='difficulties':print(DIFFICULTIES);print('custom nutrition=0/.5/1/1.5 sanity=0/1 tribes=0/1 predators=0/1 environment=0/1 permadeath=0/1');raise SystemExit
if a.action=='new':
 if path.exists():die('存档已存在，请换 --save')
 mode=a.args[0] if a.args else 'welcome'
 if mode not in (*DIFFICULTIES,'custom'):die('未知难度，使用 difficulties')
 settings=dict(DIFFICULTIES.get(mode,DIFFICULTIES['welcome']))
 if mode=='custom':
  for arg in a.args[1:]:
   k,sep,v=arg.partition('=')
   if not sep or k not in settings or v not in (('0','.5','0.5','1','1.5') if k=='nutrition' else ('0','1')):die('无效自定义设置 '+arg)
   settings[k]=float(v) if k=='nutrition' else v=='1'
 elif len(a.args)>1:die('预设难度不接受额外设置')
 s={'difficulty':mode,'difficulty_settings':settings,'seed':random.SystemRandom().randrange(2**63),'turn':0,'time':8.,'x':46,'y':26,'weather':'晴','stats':dict.fromkeys(['health','carb','fat','protein','water','energy','sanity'],85.),'bag':{},'camps':{},'wounds':[],'parasites':0,'fever':0,'dirt':0,'seen':['46,26'],'used':{},'dead':False,'enemy':None};s['stats']['health']=85;s['stats']['sanity']=100;
 if not settings['nutrition']:s['stats'].update(dict.fromkeys(('carb','fat','protein','water','health'),100))
 if not settings['sanity']:s['stats']['sanity']=100
 s['legacy_resource_cells']=[]
 s['starting_areas']=True
 s['blueprints_initialized']=True
 s['buildings_expanded']=True
 s['unlocked']=sorted(STARTER_BLUEPRINTS)
 spawn=choose_spawn(mode,settings,s['seed'])
 s['x'],s['y']=spawn
 s['spawn']=list(spawn)
 s['seen']=[key()]
 print('出生区域:',START_AREAS[spawn][0])
 discover();save();status();raise SystemExit
if not path.exists():die('先 new')
s=json.loads(path.read_text());cmd=a.action;args=a.args;t=s['stats'];c=camp();r=rng();i=args[0] if args else ''
s.setdefault('difficulty','welcome');s.setdefault('difficulty_settings',dict(DIFFICULTIES['welcome']));s.setdefault('legacy_resource_cells',list(s['seen']));
if cmd=='difficulty':print(s['difficulty'],difficulty());raise SystemExit
if cmd=='recover':
 if difficulty()['permadeath']:die('永久死亡模式禁止恢复')
 if not s['dead']:die('尚未死亡')
 if not s.get('checkpoint'):die('没有休息检查点')
 s=s['checkpoint'];s.setdefault('legacy_resource_cells',list(s['seen']));s['checkpoint']={k:v for k,v in s.items() if k!='checkpoint'};save();status();raise SystemExit
initialize_blueprints();migrate();migrate_durability()
if cmd=='armor':print('护甲配方及防护概率（文字版）',{k:(REC[k],v) for k,v in ARMORS.items()});print('四肢装备',s.get('equipped_armor',{}),'可装备部位',LIMBS);raise SystemExit
if cmd=='water_quality':print('当地水源',water_quality(),'水质: 清洁 water / 不卫生 unsafe_water / 污水 dirty_water');raise SystemExit
if cmd=='tool_uses':print(TOOL_USES);print('持有工具耐久:',durable_items());raise SystemExit
if cmd=='skills':print('制作总次数',s['craft_count'],'各物品制作次数',s['craft_types']);print('下次制作耐久',{k:craft_quality(k) for k in sorted(DURABLE & REC.keys())});raise SystemExit
if cmd=='storage':
 print({b:{k:len(v) for k,v in stock.items() if v} for b,stock in bins(c).items()});print('可用设施:',[b for b in ['chest',*RACKS] if c.get(b)]);raise SystemExit
if cmd=='carry_rules':print(HEAVY);print('架容量', {b:(sorted(types),cap) for b,(types,cap) in RACKS.items()});raise SystemExit
if cmd=='sites':
 print(list(enumerate(local_sites())));raise SystemExit
if cmd=='ground':
 print({k:len(v) for k,v in ground().items() if v});surface_findings(c);raise SystemExit
if cmd=='harvestables':print('分解',HARVEST,'动物尸体',CARCASSES,'腐烂尸体',ROTTEN_CARCASS,'斧砍',CHOP,'植被',VEGETATION);raise SystemExit
if cmd=='building':
 print(FUNCTIONS.get(i),BUILD.get(i), '已建',bool(c.get(i)))
 if i in BUILD:print('蓝图：已解锁' if i in s['unlocked'] else '蓝图未解锁：'+BLUEPRINT_HINTS[i])
 raise SystemExit
if cmd=='item':
 print(i,'手持上限',HEAVY.get(i),'重量来源','图鉴' if i in VERIFIED_WEIGHT else '估算','重量',W.get(i,.2),'食物属性',FOOD.get(i),'精力',FOOD_ENERGY.get(i,0),'理智',SANITY_FOOD.get(i,0),'食物中毒',FOOD_POISON.get(i,0),'合成',REC.get(i),'建造',BUILD.get(i),'武器属性',WEAPONS.get(i));raise SystemExit
if cmd=='blueprints':
 if i=='locked':print({b:BLUEPRINT_HINTS[b] for b in BUILD if b not in s['unlocked']})
 elif i:die('使用 blueprints 或 blueprints locked')
 else:print({b:d for b,d in BUILD.items() if b in s['unlocked']})
 raise SystemExit
if cmd=='locations':
 print({f'{x}W{y}S':v for (x,y),v in POI.items()});raise SystemExit
if cmd=='containers':print('当地与随身容器',[(k,v['item'],v['where'],round(v['volume'],1),v['quality'],v['ingredient'],v['ready'],v.get('site')) for k,v in vessels().items() if local_vessel(v)]);print('空容器背包',{k:bagcount(k) for k in CAPACITY});raise SystemExit
if cmd=='season':print('当前季节', '旱季' if season_at(s['time'])[0]=='dry' else '雨季','；天气',s['weather'],'；水源',water_quality());raise SystemExit
if cmd=='help' and a.legacy_v037:print('v0.37 兼容模式：无参数 hunt、capture 物种、collect_trap snare 和单参数普通净水器按旧流程；新版编号补水仍可用。')
if cmd=='help':print('活捉：capture 物种 → tie_animal → carry_animal → move → pen_animal → untie_animal 编号；套索：arm_trap snare → collect_trap snare（活捉已固定）→ carry_animal。信任≥80：whistle 编号 → move → pen_animal 转栏。animals 查看，drop_animal 临时放下。')
if cmd=='help':print('普通／竹制净水器：filter_status 查地块；place_container 容器编号 ground 净水器地块；filter_water 源编号 load [水量] 或 filter_water 源编号 接水编号 [水量]（自动摆放），再等净水滤出。若同格也有泥净水器，用 load 明确倒进普通净水器。')
if cmd=='help':print('主动打猎：hunt 观察（五格）；hunt status 查猎物；hunt approach 靠近一格；hunt shoot [BOW] 放箭；hunt axe [AXE] 处理近处停住的犰狳；hunt track 追血迹或走到尸体旁；hunt turtle 在有水河岸找龟，靠近后 hunt knife；hunt leave 放弃。距离是当前地图格内的猎物距离。');print('困难档 king：在完工屋顶的同格或上下左右相邻一格执行 save_checkpoint；睡床不存复活点。死亡后用 recover。');print('blueprints 查已知蓝图；blueprints locked 查缺失条件；building ITEM 查单项');print('野人搏斗：fight [WEAPON/fist] 每次一回合（可用 stone_axe 或旧式 axe）；flee N/S/E/W；美洲豹只能 fight，可打退或击杀；ground / pickup arrow ground COUNT / butcher native');print('resources | remove_stump INDEX | gather larva INDEX | collect_nest INDEX | mount_torch INDEX | gate open/close | elevator INDEX | move DIR sled | fill_insects ITEM | pottery bowl/big_bowl/bottle | stretch_frog | pickup dead_bird | butcher rotten_carcass');print('shelter INDEX / shelter outside 选择所在建筑地块');print('season | status 查看季节与营地烟雾暴露');print('food_values [ITEM] | food_timers | eat_rack dry/smoke | cook_slot ITEM | collect_cooked INDEX | eat_cooked INDEX');print('containers | place_container ITEM/ID ground/fire/bag [SITE for ground] | take_container ID | fill_container ID river | pour SRC DST [UNITS] | empty_container ID | drink_container ID | soup ID ITEM | wait HOURS | avoid | strike_hazard | move N/S/E/W [careful/normal/run] [地块编号]；look 查看出口');print('hygiene | swim | treat INDEX hand/needle/fish_bone/maggots/ants');print('armor | equip_armor ITEM LIMB | unequip_armor LIMB | water_quality | drink water/unsafe_water/dirty_water/river/rain | fill [river/rain] | boil [unsafe_water/dirty_water] | filter_water 源容器编号 [接水容器编号] [水量]；旧式 filter_water [unsafe_water/dirty_water]');print('skills | tool_uses | clear INDEX [TOOL] | chop ITEM [TOOL] | knock_coconut TOOL | demolish INDEX BUILDING [AXE] | cancel_blueprint INDEX');print('storage | carry_rules | stash ITEM FACILITY [COUNT] | retrieve ITEM FACILITY [COUNT] | pickup ITEM ground COUNT | drop ITEM ground COUNT');print('sites | ground | pickup ITEM [INDEX] | drop ITEM [INDEX] | harvestables | butcher SPECIES | harvest ITEM | chop ITEM | clear INDEX | take_mud | deposit_mud | drop_mud | extinguish [水物品/容器编号/torch] | fire remains | build ITEM [stage/blueprint] [INDEX] | climb INDEX | descend | cross INDEX');print('building ITEM | fuel ITEM | filter_water | draw_water SOURCE [接水容器编号] [水量] | shower | mixwater 容器编号 [水量] / mixwater 水物品 | mix | bricks | start_dry ITEM | smoke ITEM | charcoal | smelt | collect_job KIND | arm_trap TYPE [BAIT] | collect_trap TYPE | plots | crops | seed ITEM | dry_seed ITEM | plant CROP INDEX | harvest INDEX | till INDEX | water_plot INDEX [容器编号/water/unsafe_water/dirty_water] | fertilize INDEX ITEM | compost_add ITEM | compost_collect | fill_trough ITEM | animal_food | animals | leaf_pile ITEM | name_animal INDEX NAME | pet INDEX');print('new status look bag map recipes inspect | gather ITEM | move N/S/E/W | craft ITEM | build ITEM | eat ITEM | drink water/river/rain | fill | boil | light | cook ITEM | dry ITEM | sleep HOURS / sleep until HH:MM | wash | treat INDEX ITEM | hunt | fish | fight | flee | plant | harvest | checktrap | drop ITEM | stash ITEM | retrieve ITEM | torch | queen | ants | colonize | honey | capture SPECIES | feed ITEM | water_animals ITEM/容器编号 [水量] | clean | breed | pet');raise SystemExit
if cmd=='filter_status':
 local_sites();site=filter_site(c)
 if site is None:die('本格没有普通或竹制净水器')
 print('净水器地块',site,'；入水槽',round(c.get('filter_intake',{}).get('volume',0.),2),'/',FILTER_INTAKE_CAPACITY,'；每游戏小时',FILTER_RATE,'单位')
 print('下方容器',[(k,round(v['volume'],2),CAPACITY[v['item']],v['quality']) for k,v in filter_receivers(key(),site)]);raise SystemExit
if cmd=='crops':print(CROPS);print('肥料',FERT);raise SystemExit
if cmd=='plots':
 print([(j,{**q,'growth_goal':crop_goal(q)} if q['crop'] else q) for j,q in enumerate(plots(c))]);raise SystemExit
if cmd=='animal_food':print(FEED);raise SystemExit
if cmd=='hunt' and args==['status']:
 prey=hunt_state()
 if not prey:die('当前没有追踪的猎物；先用 hunt 观察')
 show_hunt(prey);raise SystemExit
if cmd=='animals':
 print(list(enumerate(c.get('animals',[]))))
 if live_capture(c):print('本地活捉待处理：',live_capture(c))
 if s.get('carried_animal'):print('正在搬运：',s['carried_animal'])
 if s.get('following_animal'):print('正在跟随：',s['following_animal'])
 raise SystemExit
if cmd=='status':status();raise SystemExit
if cmd=='food_values':
 if i=='soups':print({k:dict(zip(('carb','fat','protein','energy','sanity'),v)) for k,v in SOUPS.items()},'水分由容器实际水量决定');raise SystemExit
 print({k:{'carb':v[0],'fat':v[1],'protein':v[2],'water':v[3],'energy':FOOD_ENERGY.get(k,0),'sanity':SANITY_FOOD.get(k,0),'poison':FOOD_POISON.get(k,0)-(1 if k=='water_lily' else 0),'parasites':FOOD_PARASITES.get(k,0),'shelf_hours':SHELF_LIFE.get(k,v[4])} for k,v in FOOD.items() if not i or i==k});raise SystemExit
if cmd=='food_timers':print('保质期小时',SHELF_LIFE,'背包剩余小时',freshness(s['bag']),'地面',freshness(c.get('ground',{})),'库存',{k:freshness(v) for k,v in c.get('storage_bins',{}).items()},'加工槽',c.get('jobs',[]),'烹饪槽',c.get('food_slots',[]));raise SystemExit
if cmd=='bag':print({k:len(v) for k,v in s['bag'].items() if v});print('逐件耐久',durable_items());raise SystemExit
if cmd=='map':
 print('每格边长（文字版自定）:',GRID_METERS,'米；已探索:',s['seen'])
 print('走过的坡道和独木桥:',s.get('known_routes',{}));raise SystemExit
if cmd=='recipes':print('制作',REC,'建造',BUILD);raise SystemExit
if cmd=='inspect':print(list(enumerate(s['wounds'])));raise SystemExit
if cmd=='hygiene':print('脏污',round(s['dirt'],2),'/5；水蛭',sum(w['type']=='leech' for w in s['wounds']),'；失眠',s.get('insomnia',0),'；理智',round(t['sanity'],1),'；持续清醒',round(s.get('awake_hours',0),1),'小时');print('理智每小时疾病损耗',SANITY_DRAIN,'寄生虫每个0.5；低于40幻听，低于20可能幻象，0风险增大。');raise SystemExit
if cmd=='resources':print('本地资源点（当前可采/总点/最近恢复小时）',resource_report());print('地表资源规则',RESOURCE_GROUPS,'植被再生小时',REGROW_HOURS);raise SystemExit
if cmd=='look':
 show_visible();show_routes();surface_findings(c);print('本地资源点:',resource_report());print('地块:',[(j,q['terrain'],q['buildings'],q.get('project'),{k:len(v) for k,v in q.get('objects',{}).items() if v}) for j,q in enumerate(local_sites())]);status();raise SystemExit
if s['dead']:die('已死亡')
if s['enemy'] and cmd not in ('fight','flee'):die('先处理威胁')
if any(hands().values()) and cmd not in ('pickup','drop','stash','retrieve','move','build','craft','harvest','chop','gather','bricks','leaf_pile','avoid','flee','fight'):die('双手搬运中，先放下材料')
if s.get('carried_mud') and cmd not in ('deposit_mud','drop_mud','move','avoid','flee','fight'):die('手持泥巴，先放入搅拌器或 drop_mud')
h=.5
if cmd=='save_checkpoint':
 if args:die('使用 save_checkpoint，不需要参数')
 if difficulty()['permadeath']:die('永久死亡模式没有复活点')
 if s.get('difficulty')!='king':die('此难度在床上睡醒时自动更新复活点')
 if local_poison():die('先避开附近的毒物，再保存复活点')
 if not completed_roof_nearby():die('困难档需要同一地图格或上下左右相邻一格内有完工屋顶，才可保存复活点')
 set_checkpoint();save()
 print(f'已在 {key()} 保存复活点');raise SystemExit
if cmd=='shelter':
 if i=='outside':s.pop('player_site',None)
 else:
  site_at(i);s['player_site']=int(i)
 h=.05
elif cmd=='place_container':
 where=args[1] if len(args)>1 else 'ground'
 site=ground_site(args[2]) if where=='ground' and len(args)>2 else None
 if i in CAPACITY:new_vessel(i,where,site)
 else:
  v=vessel(i)
  if where not in ('ground','fire','bag'):die('位置 ground/fire/bag')
  if where=='bag' and v['item'] not in PORTABLE_BIDONS:die('只有水壶或陶水瓶能装液带走')
  if where=='bag' and v['where']!='bag' and weight()+W.get(v['item'],.4)+v['volume']*.01>65:die('背包过重')
  if where=='fire' and v['item'] not in FIRE_VESSELS:die('此容器不能上火')
  check_slot(where,i);v.update(where=where,coord=key(),site=site)
 h=.1
elif cmd=='take_container':
 v=vessel(i)
 if v['item'] in PORTABLE_BIDONS:
  if v['where']!='bag' and weight()+W.get(v['item'],.4)+v['volume']*.01>65:die('背包过重')
  v.update(where='bag',coord=key())
 else:
  if v['volume']>0:die('先饮用、倒空或转移液体')
  if not add(v['item']):die('背包满')
  del vessels()[i]
 h=.1
elif cmd=='fill_container':
 v=vessel(i)
 if len(args)<2 or args[1]!='river' or not water_quality():die('需要河流')
 if v['where']=='fire':die('火上容器使用 pour 倒入水')
 if v['item'] not in PORTABLE_BIDONS and v['where']!='ground':die('碗需放到地面')
 put_water(v,water_quality(),CAPACITY[v['item']]);h=.2
elif cmd=='pour':
 if len(args)<2 or args[1]==i:die('pour SRC DST [UNITS]')
 src,dst=vessel(i),vessel(args[1]);n=float(args[2]) if len(args)>2 else src['volume']
 if not math.isfinite(n) or n<=0 or src['volume']<=0 or src['ingredient']:die('需要可转移的水；汤不能转移')
 n=put_water(dst,src['quality'],min(n,src['volume']));src['volume']-=n
 if src['volume']<=1e-6:clear_liquid(src)
 print('倒水',round(n,2),'单位');h=.1
elif cmd=='empty_container':clear_liquid(vessel(i));h=.1
elif cmd=='drink_container':
 v=vessel(i)
 if not v['volume'] or (v['ingredient'] and not v['ready']):die('没有可饮用液体')
 water_infection(v['quality']);t['water']+=v['volume']
 if v['ingredient']:
  ing=v['ingredient'];carb,fat,protein,energy,sanity=SOUPS[ing]
  for k,n in zip(('carb','fat','protein','energy','sanity'),(carb,fat,protein,energy,sanity)):t[k]+=n
  if ing=='water_lily':s['food_poison']=0
  if ing=='soursop':s['parasites']=max(0,s['parasites']-3)
  if ing=='bone':s['food_poison']=max(0,s.get('food_poison',0)-3)
  if ing in ('quassia_flower','bone'):s['fever']=max(0,s['fever']-(5 if ing=='quassia_flower' else 3))
  if ing in ('tobacco','lily_leaf'):s['wounds']=[w for w in s['wounds'] if w['type']!='venom']
  if ing in ('mushroom','blue_mushroom'):s['parasites']=max(0,s['parasites']-(1 if ing=='mushroom' else 2))
 clear_liquid(v);h=.1
elif cmd=='soup':
 v=vessel(i);ing=args[1] if len(args)>1 else ''
 if v['where']!='fire' or c.get('fire_until',0)<=s['time'] or not v['volume'] or v['quality']!='water' or v['ingredient'] or ing not in SOUPS:die('需要燃烧火堆、清洁水及可炖煮食材')
 take(ing);v.update(ingredient=ing,ready=False,progress=0.);h=.1
elif cmd=='wait':
 h=float(i)
 if not math.isfinite(h) or not 0<h<=10:die('等待0至10小时')
elif cmd=='avoid':
 if not local_poison():die('附近没有毒物预警')
 s.pop('poison_threat',None);print('谨慎后退，离开毒物攻击范围');h=.1
elif cmd=='strike_hazard':
 q=local_poison()
 if not q:die('附近没有毒物')
 weapons={k for k in WEAPONS if 'spear' in k and has(k)}
 if not weapons:die('需要长矛远距离处理毒物')
 tool_use([(weapons,3)]);s.pop('poison_threat',None);print('已清除毒物');h=.25
elif cmd=='equip_armor':
 limb=args[1] if len(args)>1 else ''
 if i not in ARMORS or limb not in LIMBS or not has(i):die('需要护甲及有效四肢部位')
 eq=s.setdefault('equipped_armor',{})
 if limb in eq:die('先卸下旧护甲')
 vals=s['bag'][i];idx=max(range(len(vals)),key=lambda j:decode_dur(vals[j]));eq[limb]={'item':i,'durability':decode_dur(vals.pop(idx))};h=.1
elif cmd=='unequip_armor':
 eq=s.setdefault('equipped_armor',{})
 if i not in eq:die('该部位无护甲')
 piece=eq.pop(i)
 if not receive(piece['item'],[encode_dur(piece['durability'])]):die('背包无空间')
 h=.1
elif cmd=='pickup':
 v=(site_at(args[1]).get('objects',{}) if len(args)>1 and args[1]!='ground' else ground()).get(i,[])
 if not v and i=='dead_bird' and (len(args)==1 or args[1]=='ground'):
  if len(args)>2 and args[2]!='1':die('每次可捡一只野外死鸟')
  name,node=resource_take(i)
  if not add(i):die('背包满')
  resource_mark(name,node);print('捡起死鸟，可用 harvest dead_bird 分解');v=None
 elif not v:die('地面没有此物')
 n=int(args[2]) if len(args)>2 else 1
 if v is not None:
  if n<1 or n>len(v) or not receive(i,v[:n]):die('数量不足或背包/双手已满')
  del v[:n]
 h=.1
 if i=='mud_brick':s['dirt']=min(5,s['dirt']+n*.5)
elif cmd=='clear':
 q=site_at(i);kind=q['terrain']
 if q['buildings'] or q.get('project') or kind not in VEGETATION:die('不能清理此地块')
 if kind!='rock':
  options=[(AXES,5),(PICKS,12)]
  if kind in ('small_tree','bush','palm','banana_tree','bamboo_cluster'):options.append((BLADES,3 if kind in ('bush','palm','banana_tree') else 8))
  tool_use(options,args[1] if len(args)>1 else None)
 q['terrain']='empty';q['regrow']=kind;q['regrow_at']=s['time']+REGROW_HOURS.get(kind,120);yield_items=dict(VEGETATION[kind]);yield_items.pop('banana',None);produce(yield_items);h=1
elif cmd=='remove_stump':
 q=site_at(i)
 if stump_larvae(q) is None:die('此处没有可移除树桩')
 tool_use([(AXES,3),(PICKS,6)])
 kind=q.pop('regrow');q.pop('regrow_at',None);q.pop('larva_ready_at',None)
 produce({'bamboo_stick' if kind.startswith('bamboo') else 'stick':1})
 print('已移除树桩，此处不再长回原来的树');h=.25
elif cmd=='butcher':
 if i=='rotten_carcass':
  name,node=resource_take(i);resource_mark(name,node);produce(ROTTEN_CARCASS)
 else:
  bodies=c.get('carcasses',[]);z=next((z for z in bodies if z['species']==i),None)
  if not z:die('地面无此动物尸体')
  fresh=s['time']<z['expires']
  if fresh:tool_use([({'stone_blade'} if i=='turtle' else BLADES,4)],args[1] if len(args)>1 else None)
  bodies.remove(z);produce(CARCASSES[i] if fresh else ROTTEN_CARCASS)
 s['dirt']=min(5,s['dirt']+2);h=.5
elif cmd=='chop' or (cmd=='harvest' and i in HARVEST):
 table=CHOP if cmd=='chop' else HARVEST
 if i not in table or not has(i):die('缺少可加工物品')
 if cmd=='chop':tool_use([(AXES,5),(BLADES,7),(PICKS,12)],args[1] if len(args)>1 else None)
 take(i);produce(table[i]);h=.25
elif cmd=='knock_coconut':
 if not any(q['terrain']=='palm' for q in local_sites()):die('没有棕榈树')
 name,node=resource_take('green_coconut')
 if i in ('stone','small_stone'):take(i)
 elif i in BOWS:
  if not has('arrow') or not has(i):die('需要弓箭')
  v=shoot_arrow();tool_use([({i},2)],i)
  if v is not None:ground().setdefault('arrow',[]).append(v)
 elif i in WEAPONS and 'spear' in i:tool_use([({i},3)],i)
 else:die('使用 knock_coconut stone / small_stone / 弓 / 矛的英文名称')
 resource_mark(name,node);produce({'green_coconut':r.randint(1,2)});h=.25
elif cmd=='cancel_blueprint':
 q=site_at(i);b=q.get('project')
 if not b:die('此地块没有施工中蓝图')
 invested=c.get('projects',{}).pop(b,{})
 q['project']=None
 for mat,n in invested.items():ground().setdefault(mat,[]).extend([expiry(mat)]*n)
 print('取消蓝图，已投入材料全部落地',invested);h=.1
elif cmd=='demolish':
 q=site_at(i);b=args[1] if len(args)>1 else '';idx=int(i)
 if b not in q['buildings'] or b not in BUILD:die('指定地块没有此建筑')
 remaining=[v for v in q['buildings'] if v!=b];project=q.get('project')
 if b in SUPPORT and (remaining or project):die('先拆附属建筑并取消施工蓝图')
 if b in DOORWAYS and set(remaining)&DOORS and not set(remaining)&DOORWAYS:die('先拆门')
 if b=='wall' and ('mud_wall' in remaining or project=='mud_wall'):die('先拆泥墙或取消泥墙蓝图')
 if b in FLOORS and (any(v not in SUPPORT|ATTACH or v in ('ladder','bamboo_ladder','cargo_elevator') for v in remaining) or project):die('先拆地板上的设施、梯子或施工蓝图')
 if b in TREE and any('footbridge' in v['buildings'] or v.get('project')=='footbridge' for v in local_sites()):die('先拆除本地连接桥及其蓝图')
 if c.get('elevated')==idx and b in SUPPORT|{'floor','ladder','bamboo_ladder','climbing_rope','footbridge','cargo_elevator'}:die('先 descend 返回地面')
 if b=='pen' and (c.get('animals') or c.get('trough') or c.get('water_trough') or c.get('insect_trough') or any(v in c.get('projects',{}) for v in ('trough','water_trough','insect_trough'))):die('先清空动物并拆除食水槽及其蓝图')
 jobkind={'dryer':'dry','smoker':'smoke','charcoal_furnace':'charcoal','forge':'smelt'}.get(FACILITY_VARIANTS.get(b,b))
 if jobkind and any(j['kind']==jobkind for j in c.get('jobs',[])):die('先完成并收取设施加工物')
 if b in (FIRES|{'grill'}) and (c.get('fire_until',0)>s['time'] or c.get('food_slots') or any(v.get('where')=='fire' and v.get('coord')==key() for v in vessels().values())):die('先灭火并清空烹饪槽及容器')
 plot=None
 if b in ('plot','large_plot'):
  matches=[v for v in plots(c) if v['box']==b and plot_site(c,v)==idx]
  if matches:plot=matches[0]
 tool_use([(AXES,8)],args[2] if len(args)>2 else None)
 q['buildings'].remove(b)
 if b=='cargo_elevator':q.pop('cargo_up',None)
 if b in GATES:c.pop('gate_open',None)
 if b=='insect_trough':c.pop('insect_feed',None)
 if b in ('torch_stand','torch_holder') and not set(q['buildings'])&{'torch_stand','torch_holder'}:q.pop('torch_until',None)
 if b=='parrot_nest':q.pop('nest_ready_at',None)
 if plot is not None:plots(c).remove(plot)
 if not any(b in v['buildings'] for v in local_sites()):
  c.pop(b,None)
  for mat,vals in bins(c).pop(b,{}).items():ground().setdefault(mat,[]).extend(vals)
  if b=='mud_mixer':ground().setdefault('mud_brick',[]).extend([-1]*int(c.get('bricks',0)))
  if b=='beehive':ground().setdefault('honey',[]).extend([expiry('honey')]*int(c.get('honey',0)))
  for field in {'collector':('rain',),'bamboo_collector':('rain',),'mud_filter':('cleanwater',),'mud_shower':('shower',),'mud_mixer':('mixmud','mixwater','bricks'),'beehive':('queen','honey'),'composter':('compost_stock','compost_left'),'trough':('feedstock',),'water_trough':('troughwater','trough_dirty'),'pen':('animals','dung'),'trap':('checked',)}.get(b,()):c.pop(field,None)
  if b in TRAPS:
   for field in ('armed','ready_traps'):c.get(field,{}).pop(b,None)
  if b in ('filter','bamboo_filter') and not has_facility(c,'filter'):c.pop('filter_intake',None)
  if b in FIRES and not any(c.get(b) for b in FIRES):
   c.pop('fire_until',None);c.pop('embers',None);c.pop('fire_burned_hours',None)
 recovered={};lost={}
 for mat,n in BUILD[b].items():
  rate=.25 if mat in ('rope','palm_leaf','banana_leaf','leaf','mud_brick','charcoal') else .6
  k=int(n*rate);lost[mat]=n-k
  if k:recovered[mat]=k;ground().setdefault(mat,[]).extend([expiry(mat)]*k)
 print('拆除完成，材料落地',recovered,'损失',lost);h=.5
elif cmd=='take_mud':
 if cell(s['x'],s['y'])!='river':die('需要河岸')
 if s.get('carried_mud'):die('一次只能手持一份泥巴')
 s['carried_mud']=True;s['mud_discovered']=True
 learn_blueprints(MUD_BLUEPRINTS)
 s['dirt']=min(5,s['dirt']+1);h=.25
elif cmd=='deposit_mud':
 if not s.get('carried_mud') or not c.get('mud_mixer') or c.get('mixmud',0)>=2:die('需要手持泥巴及未满的搅拌器')
 c['mixmud']=c.get('mixmud',0)+1;s['carried_mud']=False;h=.1
elif cmd=='drop_mud':
 if not s.get('carried_mud'):die('没有手持泥巴')
 s['carried_mud']=False;h=.1
elif cmd=='extinguish':
 if i=='torch':
  if s.get('torch_until',0)<=s['time']:die('火把未点燃')
  s['torch_until']=0
 else:
  if c.get('fire_until',0)<=s['time']:die('火堆未点燃')
  bowls={j:v for j,v in vessels().items() if local_vessel(v) and v['item'] in FIRE_VESSELS and not v.get('ingredient') and v.get('quality') in WATERS and v['volume']>=10}
  water=i or next((w for w in reversed(WATERS) if has(w)),None)
  if water in WATERS:take(water)
  else:
   selected=bowls.get(i) if i else next(iter(bowls.values()),None)
   if selected is None:die('需要一份水，或用 extinguish 容器编号 指定装有 10 单位水的碗')
   selected['volume']-=10
   if selected['volume']<=0:clear_liquid(selected)
  stop_fire(c);print('火堆已熄灭')
 h=.1
elif cmd=='fire' and i=='remains':
 if not c.get('embers') or c.get('fire_until',0)>s['time']:die('没有可收集的火堆余烬')
 remains=c.pop('embers');produce({'ash':1,'charcoal':2} if remains is True else remains);h=.1
elif cmd in ('climb','cross','descend'):
 if cmd=='descend':
  if 'elevated' not in c:die('不在高处')
  c.pop('elevated')
 else:
  q=site_at(i);bs=set(q['buildings'])
  if cmd=='climb' and not (bs&TREE and 'climbing_rope' in bs or bs&{'ladder','bamboo_ladder'}):die('需要完成攀爬设施')
  if cmd=='cross' and ('elevated' not in c or not bs&TREE or not ('footbridge' in bs or 'footbridge' in site_at(c['elevated'])['buildings'])):die('需要连接桥')
  c['elevated']=int(i)
 h=.2
elif cmd=='fuel':
 if c.get('fire_until',0)<=s['time']:die('火未点燃')
 if i not in ('stick','small_stick','charcoal','feather','rope','plank','bamboo_stick','dry_leaf_bundle','bird_nest','fiber'):die('不是燃料')
 take(i);c['fire_until']+=4 if i=='charcoal' else 1
elif cmd=='filter_water':
 mud=c.get('mud_filter')
 ordinary=has_facility(c,'filter')
 use_ordinary=ordinary and (not mud or len(args)>=3 or (len(args)>1 and args[1]=='load'))
 if use_ordinary and a.legacy_v037 and len(args)<=1 and not i.isdigit():
  # v0.37 clients expect the old single-argument command to yield one
  # backpack water serving. Numbered commands always use the new slow filter.
  quality=i or next((k for k in WATERS[1:] if has(k)),'dirty_water')
  if quality not in WATERS[1:]:die('指定待净化水')
  if not has('bowl'):die('需要接水容器')
  if not has(quality):die('缺少 '+quality)
  take(quality)
  if not add('water'):die('背包满')
 elif use_ordinary:
  h=.1
  load_filter(c,args,h)
 elif not mud:die('需要净水器')
 elif i.isdigit():
  src=water_source(i,WATERS[1:])
  if len(args)>2:die('使用 filter_water 源容器编号 [水量]')
  request=water_units(args[1] if len(args)>1 else None,FILTER_BATCH)
  amount=min(src['volume'],request,FILTER_BATCH,max(0,8-c.get('cleanwater',0))*WATER_SERVING)
  if amount<=1e-6:die('储水已满')
  c['cleanwater']=min(8,c.get('cleanwater',0)+amount/WATER_SERVING)
  debit_water(src,amount);print('净化水',round(amount,2),'单位')
 else:
  if len(args)>1:die('旧式用法：filter_water [unsafe_water/dirty_water]')
  quality=i or next((k for k in WATERS[1:] if has(k)),'dirty_water')
  if quality not in WATERS[1:]:die('指定待净化水')
  if c.get('cleanwater',0)>7+1e-8:die('不足一份储水空间')
  take(quality);c['cleanwater']=min(8,c.get('cleanwater',0)+1)
elif cmd=='draw_water':
 if a.legacy_v037 and len(args)<=1 and i!='mud_filter':i='collector'
 if i=='river':die('河边取水请用 fill_container 容器编号 river；draw_water 只取设施储水')
 if i not in ('','mud_filter','collector'):die('使用 draw_water mud_filter/collector [容器编号] [水量]')
 source='cleanwater' if i=='mud_filter' else 'rain'
 if len(args)>1:
  if len(args)>3 or i not in ('mud_filter','collector'):die('使用 draw_water mud_filter/collector 接水容器编号 [水量]')
  dst=vessel(args[1]);stored=c.get(source,0)*WATER_SERVING
  ask=water_units(args[2] if len(args)>2 else None,CAPACITY[dst['item']])
  if stored<=1e-6:die('储水不足')
  amount=put_water(dst,'water',min(stored,ask))
  if amount<=1e-6:die('接水容器已满')
  c[source]=max(0,c.get(source,0)-amount/WATER_SERVING);print('取水',round(amount,2),'单位')
 else:
  if not has('bowl'):die('取水需要背包里有空碗（bowl），或指定接水容器编号')
  if c.get(source,0)<1-1e-8:die('净水器水量不足' if source=='cleanwater' else '集水器水量不足')
  if not add('water'):die('背包满')
  c[source]=max(0,c[source]-1)
elif cmd=='shower':
 if not c.get('mud_shower') or c.get('shower',0)<10:die('淋浴水不足')
 c['shower']-=10;s['dirt']=0
elif cmd=='mixwater':
 if not c.get('mud_mixer'):die('需要搅拌器')
 if i.isdigit() and len(args)<=2:
  src=water_source(i)
  amount=min(src['volume'],water_units(args[1] if len(args)>1 else None,src['volume']),max(0,160-c.get('mixwater',0)))
  if amount<=1e-6:die('搅拌器已满')
  debit_water(src,amount);c['mixwater']=min(160,c.get('mixwater',0)+amount)
  print('搅拌器补水',round(amount,3),'单位')
 elif i in WATERS and len(args)==1:
  if c.get('mixwater',0)>=160:die('搅拌器已满')
  take(i);c['mixwater']=min(160,c.get('mixwater',0)+25)
 else:die('使用 mixwater 容器编号 [水量]，或 mixwater 水物品')
elif cmd=='mix':
 if not c.get('mud_mixer') or c.get('mixwater',0)<160 or c.get('bricks',0):die('需要空搅拌器及160水')
 need=max(0,2-c.get('mixmud',0));pay({'mud':need,'ash':1} if need else {'ash':1});c['mixmud']=0;c['mixwater']=0;c['bricks']=6;s['dirt']=min(5,s['dirt']+2)
elif cmd=='bricks':
 if not c.get('bricks'):die('无泥砖')
 if not add('mud_brick'):die('双手已满')
 c['bricks']-=1;s['dirt']=min(5,s['dirt']+.5)
elif cmd in ('smoke','start_dry','charcoal','smelt'):
 kind={'smoke':'smoke','start_dry':'dry','charcoal':'charcoal','smelt':'smelt'}[cmd];building={'smoke':'smoker','dry':'dryer','charcoal':'charcoal_furnace','smelt':'forge'}[kind]
 if not has_facility(c,building):die('缺少 '+building)
 jobs=c.setdefault('jobs',[])
 if sum(j['kind']==kind for j in jobs)>= (4 if kind in ('dry','smoke') else 1):die('设施已满')
 if kind=='smoke' and c.get('fire_until',0)<=s['time']:die('需要火')
 if kind in ('dry','smoke'):
  if i not in ('raw_meat',*MEAT_TYPES):die('需要生肉')
  take(i)
 elif kind=='charcoal':pay({'stick':8,'tinder':1})
 else:pay({'iron_ore':1,'charcoal':3})
 jobs.append({'kind':kind,'item':prepared(i,'dried' if kind=='dry' else 'smoked') if kind in ('dry','smoke') else None,'left':{'dry':24,'smoke':8,'charcoal':12,'smelt':6}[kind]})
elif cmd=='eat_rack':
 job=next((j for j in c.get('jobs',[]) if j['kind']==i and j['left']<=0 and i in ('dry','smoke')),None)
 if not job:die('没有可食用成品')
 out=job.get('item') or ('dried_meat' if i=='dry' else 'smoked_meat')
 if job.get('finished_at',s['time'])+SHELF_LIFE[out]<=s['time']:die('成品已腐败，请收取清理')
 apply_food(out,t); c['jobs'].remove(job);h=.15
elif cmd=='collect_job':
 jobs=c.get('jobs',[]);job=next((j for j in jobs if j['kind']==i and j['left']<=0),None)
 if not job:die('尚未完成')
 out,n={'dry':('dried_meat',1),'smoke':('smoked_meat',1),'charcoal':('charcoal',5),'smelt':('melted_iron',1)}[i]
 if i in ('dry','smoke'):
  out=job.get('item') or out
  end=job.get('finished_at',s['time'])+SHELF_LIFE[out]
  if not receive('spoiled_meat' if end<=s['time'] else out,[-1 if end<=s['time'] else end]):die('背包满')
 else:
  if not add(out,n):die('背包满')
 if i=='charcoal':add('ash')
 jobs.remove(job)
elif cmd=='arm_trap':
 if i not in TRAPS or not c.get(i):die('无此陷阱')
 if i in ('fish_trap','rod_trap','prawn_trap','large_fish_trap') and not seasonal_water():die('需要水域')
 if i in c.get('armed',{}) or (i in ('bow_trap','spike_trap') and c.get('ready_traps',{}).get(i)):die('已设置')
 bait=args[1] if len(args)>1 else None
 if bait in INSECT_BAIT:
  if i not in ('rod_trap','trap','cage_trap'):die('虫饵可用于钓竿陷阱、石陷阱或笼式陷阱')
  take(bait)
 elif i in ('cage_trap','snare','rod_trap'):take(bait if bait in ('banana','nut','mushroom') else 'banana')
 c.setdefault('armed',{})[i]=s['time']+12
elif cmd=='collect_trap':
 if i in ('bow_trap','spike_trap'):die('防御陷阱会自动拦截营地烟雾引来的野人')
 if not c.get('ready_traps',{}).get(i):die('尚未触发')
 pool='fish' if i in ('fish_trap','rod_trap','prawn_trap','large_fish_trap') else 'game'
 ready=[j for j,left in local_resource(pool) if left<=1e-8]
 if i=='snare' and not a.legacy_v037 and live_capture(c):die('此处已有一只待处理的活捉动物')
 if ready and r.random()<.65:
  if i=='snare' and not a.legacy_v037:
   z=create_live_capture(c,r.choice(SNARE_SPECIES),r,bound=True)
   learn_blueprints(('pen',));print('套索活捉：',animal_label(z),'已被绳套固定；用 carry_animal 取下搬运')
  else:
   if not add('fish' if pool=='fish' else 'raw_meat',3 if i=='large_fish_trap' else 2):die('背包满')
   print('捕获成功')
   if i=='snare':learn_blueprints(('pen',))
  resource_mark(pool,ready[0])
 else:print('空陷阱')
 c['ready_traps'].pop(i);c['armed'].pop(i)
elif cmd=='water_plot':
 if len(args)>2:die('使用 water_plot 地块编号 [容器编号/水质]')
 q=getplot(c,i or '0');water_arg=args[1] if len(args)>1 else 'water'
 if q['soil']>=100:die('水分已满')
 if water_arg in WATERS:
  take(water_arg);q['soil']=min(100,q['soil']+40)
 elif water_arg.isascii() and water_arg.isdecimal():
  v=vessel(water_arg)
  if v['ingredient']:die('不能用汤浇水')
  if v['volume']<=0 or v['quality'] not in WATERS:die('容器里没有可用的水')
  used=min(10.,v['volume'],(100-q['soil'])/4)
  v['volume']-=used;q['soil']=min(100,q['soil']+4*used)
  if v['volume']<=1e-9:clear_liquid(v)
  print(f'用容器 {water_arg} 浇水 {used:.6g} 单位，土壤湿度 {q["soil"]:.6g}')
 else:die('指定容器编号或 water / unsafe_water / dirty_water')
elif cmd=='fertilize':
 q=getplot(c,i or '0');mat=args[1] if len(args)>1 else 'spoiled'
 if mat not in FERT:die('无效肥料')
 if q['fert']>=100:die('肥料已满')
 take(mat);q['fert']=min(100,q['fert']+FERT[mat])
elif cmd=='seed':
 if i not in SEEDS:die('不可分解为种子')
 out,n=SEEDS[i]
 if not has(i):die('缺少 '+i)
 if weight()-W.get(i,.2)+W.get(out,.2)*n>65:die('背包满')
 take(i);add(out,n)
elif cmd=='dry_seed':
 if i not in DRY_SEEDS:die('不是可干燥花或果实')
 take(i);c.setdefault('seed_jobs',[]).append({'item':DRY_SEEDS[i],'ready':s['time']+12});print('12小时后 collect_seed')
elif cmd=='collect_seed':
 job=next((j for j in c.get('seed_jobs',[]) if j['ready']<=s['time'] and (not i or i==j['item'])),None)
 if not job:die('无成熟干种子')
 if not add(job['item']):die('背包满')
 c['seed_jobs'].remove(job)
elif cmd=='compost_add':
 if not c.get('composter') or i not in COMPOST:die('需要堆肥箱和有机物')
 if c.get('compost_stock',0)>=100:die('堆肥箱满')
 take(i);c['compost_stock']=min(100,c.get('compost_stock',0)+20)
 if c['compost_stock']==100:c['compost_left']=24
elif cmd=='compost_collect':
 if not c.get('composter') or c.get('compost_stock',0)<100 or c.get('compost_left',24)>0:die('堆肥未完成')
 if not add('compost',2):die('背包满')
 produce({'maggots':2});c['compost_stock']=0;c['compost_left']=24
elif cmd=='fill_insects':
 if not c.get('insect_trough') or i not in INSECT_BAIT:die('需要昆虫槽和蛆虫或幼虫')
 if c.get('insect_feed',0)>=100:die('昆虫槽已满')
 take(i);c['insect_feed']=min(100,c.get('insect_feed',0)+20)
elif cmd=='pottery':
 i={'pot':'ceramic_pot','big_bowl':'ceramic_pot','jar':'ceramic_jar','bottle':'ceramic_jar'}.get(i,i)
 if not c.get('pottery_table'):die('需要陶艺台')
 if i not in POTTERY_RECIPES or len(args)!=1:die('可烧制：pottery bowl 小陶碗 / pottery big_bowl 大陶碗 / pottery bottle 陶水瓶')
 if c.get('fire_until',0)<=s['time']:die('需要点燃火堆烧制陶具')
 pay(POTTERY_RECIPES[i]);produce({i:1})
elif cmd=='stretch_frog':
 if not c.get('frog_stretcher'):die('需要青蛙固定架')
 pay({'frog':1,'small_stick':1});produce({'dart':1})
elif cmd=='mount_torch':
 q=site_at(i)
 if not set(q['buildings'])&{'torch_holder','torch_stand'}:die('该地块没有火把架')
 if q.get('torch_until',0)>s['time']:die('架上的火把还在燃烧')
 if s.get('torch_until',0)<=s['time']:die('先点燃手持火把')
 take('torch');q['torch_until']=s.pop('torch_until')
elif cmd=='fill_trough':
 if i in WATERS or i.isdigit():
  feed_water_trough(c,args)
 else:
  if not c.get('trough') or i not in FEED:die('无食槽或饲料不符')
  take(i);c['feedstock']=min(100,c.get('feedstock',0)+FEED[i])
elif cmd=='gather' and i=='larva':
 if len(args)!=2:die('使用 gather larva 地块编号，可在 ground 查看树桩')
 q=site_at(args[1]);left=stump_larvae(q)
 if left is None:die('此处没有可采集的树桩')
 if left>1e-8:die('树桩幼虫还有 %.1f 小时刷新'%left)
 if not add(i):die('背包满')
 q['larva_ready_at']=s['time']+STUMP_LARVA_HOURS;print('捡到树桩幼虫');h=.1
elif cmd=='gather':
 if i=='turtle':die('用 hunt turtle 寻找乌龟')
 if i=='dead_bird':die('使用 pickup dead_bird')
 if i=='rotten_carcass':die('使用 butcher rotten_carcass')
 if i not in BIOMES[cell(s['x'],s['y'])]:die('本地无此资源')
 if i=='mud':die('使用 take_mud')
 if i=='fish':die('使用 fish')
 if i in ('hive','anthill'):die('使用 queen 或 ants')
 name,node=resource_take(i)
 if i=='iron_ore':tool_use([(PICKS,6)])
 _,_,_,y0,y1=resource_spec(name);n=r.randint(y0,y1);resource_mark(name,node);produce({i:n});exposure(1);hazard();h=1
elif cmd=='gate':
 if not any(c.get(g) for g in GATES) or i not in ('open','close'):die('需要营地门，使用 gate open 或 gate close')
 c['gate_open']=i=='open';print('营地门已打开' if c['gate_open'] else '营地门已关闭');h=.1
elif cmd=='elevator':
 q=site_at(i)
 if 'cargo_elevator' not in q['buildings']:die('该地块没有货物升降机')
 q['cargo_up']=not q.get('cargo_up',False)
 print('载物平台已升到上层' if q['cargo_up'] else '载物平台已降到地面');h=.25
elif cmd=='move' and len(args)>1 and args[1]=='sled':
 if s.get('carried_animal'):die('搬运动物时不能拉雪橇，先放下或入栏')
 if not c.get('sled'):die('本地没有雪橇')
 x,y,route=route_for_move(i.upper(),'careful')
 if route!='trail':die('雪橇只能走平缓林路')
 dest=s['camps'].get(f'{x},{y}',{})
 if dest.get('sled') or 'sled' in dest.get('projects',{}):die('目的地已有雪橇或施工蓝图')
 stock=bins(c).pop('sled',{})
 c.pop('sled')
 for q in local_sites():
  if 'sled' in q['buildings']:q['buildings'].remove('sled')
 s['x'],s['y']=x,y;s.pop('player_site',None);s.pop('poison_threat',None);c.pop('elevated',None)
 target=camp();sites=local_sites()
 slot=next((q for q in sites if q['terrain']=='empty' and not q['buildings'] and not q.get('project') and not any(q.get('objects',{}).values())),None)
 if slot is None:
  slot={'terrain':'empty','buildings':[],'project':None};sites.append(slot)
 slot['buildings'].append('sled');target['sled']=True;bins(target)['sled']=stock
 discover()
 if key() not in s['seen']:s['seen'].append(key())
 print('已将雪橇和货物拉到',key());h=travel_hours(x,y,'careful')*1.5
 hazard('careful');exposure(h)
elif cmd=='move':
 pace=args[1] if len(args)>1 else 'normal'
 if pace not in ('careful','normal','run'):die('速度 careful/normal/run')
 if pace=='run' and s.get('carried_animal'):die('抱着动物不能跑，请用 normal 或 careful')
 x,y,route=route_for_move(i.upper(),pace,args[2] if len(args)>2 else None)
 s.pop('player_site',None);s.pop('poison_threat',None);c.pop('elevated',None)
 remember_route(x,y,route)
 s['x'],s['y']=x,y;discover()
 if key() not in s['seen']:s['seen'].append(key())
 if s.get('carried_mud') or has('mud_brick') or (cell(x,y)=='river' and s['weather']!='晴'):s['dirt']=min(5,s['dirt']+1)
 h=travel_hours(x,y,pace)*ROUTE_TIME[route]*(1.35 if s.get('carried_animal') else 1)
 print(f'经{ROUTE_NAMES[route]}移动 {GRID_METERS} 米，预计游戏时间 {h*60:.1f} 分钟')
 hazard(pace);exposure(h)
elif cmd in ('craft','build'):
 table=REC if cmd=='craft' else BUILD
 if i not in table:die('未知配方')
 if cmd=='build' and i not in s['unlocked']:die('蓝图未解锁：'+BLUEPRINT_HINTS[i])
 if cmd=='build':
  stage='stage' in args[1:]; blueprint='blueprint' in args[1:];idx=next((z for z in args[1:] if z not in ('stage','blueprint')),None);qsite=placement(i,idx)
  if i in c.get('projects',{}) and qsite.get('project')!=i:die('先完成已有同类工程')
  if qsite.get('project') and not stage:die('请使用 stage 继续施工')
 if cmd=='build' and i in ('fish_trap','rod_trap','prawn_trap','large_fish_trap') and not seasonal_water():die('需要水域')
 if cmd=='build' and i in ('trough','water_trough','insect_trough') and not c.get('pen'):die('先建围栏')
 if cmd=='build' and i in GATES and any(c.get(g) for g in GATES):die('当前坐标已有营地门')
 if cmd=='build' and i in (FACILITY_VARIANTS.keys()|FACILITY_VARIANTS.values()) and has_facility(c,i):die('当前坐标已有同功能设施')
 if cmd=='build' and c.get(i) and i not in ('plot','large_plot','frame','floor','roof','wall','mud_wall','ladder','climbing_rope','footbridge') and i not in FLOAT|TREE:die('本坐标已有此功能设施')
 if cmd=='build' and blueprint:
  if stage or qsite.get('project'):die('蓝图已存在或参数冲突')
  qsite['project']=i;c.setdefault('projects',{})[i]={};tick(.05);save();status();raise SystemExit
 if cmd=='build' and stage:
  qsite['project']=i
  progress=c.setdefault('projects',{}).setdefault(i,{})
  for mat,n in table[i].items():
   q=min(n-progress.get(mat,0),count(mat))
   if q:take(mat,q);progress[mat]=progress.get(mat,0)+q
  if all(progress.get(mat,0)>=n for mat,n in table[i].items()):
   if i in ('plot','large_plot'):new_plot(c,i)
   else:c[i]=True
   del c['projects'][i];finish_site(qsite,i);print('完工',i)
  else:print('剩余材料',{mat:n-progress.get(mat,0) for mat,n in table[i].items() if n>progress.get(mat,0)})
  tick(.5);save();status();raise SystemExit
 if cmd=='build' and i in c.get('projects',{}):die('请使用 build ITEM stage 继续')
 pay(table[i]);
 if cmd=='craft':
  if not add(i):die('成品无法放入背包或手中，先腾空间')
  if i in DURABLE:
   quality=craft_quality(i);s['bag'][i][-1]=encode_dur(quality);print('制作初始耐久',quality)
  s['craft_count']+=1;s['craft_types'][i]=s['craft_types'].get(i,0)+1
 elif i in ('plot','large_plot'):new_plot(c,i)
 else:c[i]=True
 if cmd=='build':finish_site(qsite,i)
 h=1 if cmd=='craft' else 2
elif cmd=='eat':
 if i not in FOOD and not i.startswith('spoiled'):die('不可食用')
 take(i)
 if i.startswith('spoiled'):t['sanity']-=5
 if i.startswith('spoiled'):s['food_poison']=s.get('food_poison',0)+3
 else:
  apply_food(i,t)
  if i=='coconut':produce({'shell':2})
  if i=='brazil_nut':produce({'brazil_nut_shell':1})
  if s['dirt']>0 and r.random()<min(1,s['dirt']*.2):s['parasites']+=1
  s['parasites']=max(0,s['parasites']+FOOD_PARASITES.get(i,0))
  if i=='water_lily':s['food_poison']=max(0,s.get('food_poison',0)-1)
 h=.15
elif cmd=='drink':
 if i=='river':
  if not seasonal_water():die('当地水源干涸或没有河流')
  water_infection(water_quality())
 elif i=='rain':
  if c.get('rain',0)<1:die('无雨水')
  c['rain']-=1
 elif i in WATERS:take(i);water_infection(i)
 else:die('未知水源')
 t['water']+=25;h=.1
elif cmd=='fill':
 die('v0.14 请使用 place_container 和 fill_container / pour；雨水用露天碗自动收集')
elif cmd=='light':
 if not any(c.get(b) for b in FIRES) or not any(has(k) for k in FIRETOOLS-{'plank'}):die('需要火堆和取火器')
 if s['weather']!='晴' and not fire_sheltered(c):die('雨中无法点火')
 if c.get('fire_until',0)>s['time']:die('已经点燃')
 if c.get('embers'):die('先收集余烬')
 tinder_take(i or next((k for k in sorted(TINDER) if has(k)),'tinder'));tool_use([(FIRETOOLS-{'plank'},5)]);c['fire_until']=s['time']+(16 if c.get('campfire') else 8);c['fire_burned_hours']=0
elif cmd=='cook_slot':
 if c.get('fire_until',0)<=s['time']:die('需要燃烧的火堆')
 if i not in RAW_COOKABLE:die('需要生肉或鱼')
 slots=c.setdefault('food_slots',[])
 used=sum(v.get('where')=='fire' and v.get('coord')==key() for v in s.get('containers',{}).values())
 if len(slots)+used >= (4 if c.get('stone_ring') or c.get('grill') or c.get('campfire') or c.get('fireside_wall') else 2):die('烹饪槽满')
 take(i);slots.append({'item':prepared(i,'cooked'),'left':.25});h=.25
elif cmd in ('collect_cooked','eat_cooked'):
 slots=c.get('food_slots',[])
 try:idx=int(i);slot=slots[idx];assert idx>=0
 except:die('无此烹饪槽')
 if slot['left']>0:die('尚未熟透')
 out=slot['item']
 if cmd=='collect_cooked':
  if not add(out):die('背包满')
 else:
  apply_food(out,t)
 slots.pop(idx);h=.15
elif cmd in ('boil','cook','dry'):
 if cmd!='dry' and c.get('fire_until',0)<=s['time']:die('需要燃烧的火堆')
 if cmd=='boil':
  quality=i or next((k for k in WATERS[1:] if has(k)),'dirty_water')
  if quality not in WATERS[1:] or not has('bowl'):die('需要容器及待净化水')
  take(quality);add('water')
 elif cmd=='cook':
  if i not in RAW_COOKABLE:die('只能烹饪肉或鱼')
  take(i);produce({prepared(i,'cooked'):1})
 else:
  if not has_facility(c,'dryer') or (s['weather']!='晴' and not sheltered(c,'dryer')):die('需要干燥架及避雨条件')
  i=i or 'raw_meat'
  if i not in ('raw_meat',*MEAT_TYPES):die('需要生肉')
  take(i);produce({prepared(i,'dried'):1});h=24
elif cmd=='sleep':
 try:
  if i=='until':
   hh,mm=map(int,args[1].split(':'))
   if len(args)!=2 or not (0<=hh<24 and 0<=mm<60):raise ValueError
   h=(hh+mm/60-s['time']%24)%24
   if h<1e-8 or h>24-1e-8:h=24
  else:
   if len(args)!=1:raise ValueError
   h=float(i)
  if not math.isfinite(h) or not 0<h<=8:raise ValueError
 except (ValueError,IndexError):die('sleep HOURS (0至8小时) 或 sleep until HH:MM')
 bed=bool(any(c.get(b) for b in BEDS))
 risk=0 if c.get('log_bed') else .10 if bed else .60
 if c.get('fire_until',0)>s['time']:risk*=.5
 s['awake_hours']=0;remaining=h;slept=0;old_insomnia=s.get('insomnia',0)
 while remaining>1e-8 and not s['dead']:
  step=min(.25,remaining);slept+=step;remaining-=step
  t['energy']+=step*10;s['insomnia']=max(0,old_insomnia-int(slept//2))
  t['sanity']+=step*(2 if bed else -.5)
  if not bed:s['dirt']=min(5,s['dirt']+step*.3)
  s['fever']=max(0,s['fever']-step*.5)
  tick(step)
 new_worm=not s['dead'] and difficulty()['environment'] and r.random()<risk
 if new_worm:s['wounds'].append({'limb':r.choice(LIMBS),'type':'worm'})
 print('实际睡眠',round(slept,3),'小时')
 if new_worm:print('睡醒后发现新的皮下虫！使用 inspect 检查伤处。')
 if not s['dead'] and not difficulty()['permadeath'] and s.get('difficulty')!='king' and bed:set_checkpoint()
 save();status();raise SystemExit
elif cmd=='swim':
 if not water_quality():die('需要水域')
 s['dirt']=0;h=.5;exposure(h)
elif cmd=='wash':
 if not water_quality():die('需要水源；露天雨水自动缓慢去污')
 s['dirt']=0
elif cmd=='treat':
 try:idx=int(i);w=s['wounds'][idx];med=args[1]
 except:die('treat INDEX ITEM')
 allowed={'leech':'hand','worm':'needle','bleed':'bandage','venom':'tobacco_bandage','infection':'bandage','rash':'bandage'}
 if med!=allowed[w['type']] and (w['type'],med) not in (('worm','fish_bone'),('infection','maggots'),('bleed','ants')):die('治疗不匹配')
 if w['type']=='infection' and s['dirt']>0:die('先清洗')
 if med!='hand':take(med)
 if w['type']=='leech':h=(1/60)/ACTION_TIME_FACTOR
 if med=='maggots':w['type']='bleed';t['sanity']-=3
 elif med=='ants':s['wounds'].pop(idx);t['sanity']-=2
 elif w['type']=='worm':w['type']='bleed';t['sanity']-=2
 elif w['type']=='bleed' and s['dirt']>0 and r.random()<s['dirt']*.12:w['type']='infection';s['fever']+=1;print('脏污导致伤口感染')
 else:s['wounds'].pop(idx)
elif cmd in ('fight','flee') and s['enemy']=='native':
 h=native_round(cmd,i)
elif cmd in ('fight','flee') and s['enemy']=='jaguar':
 h=jaguar_round(cmd,i)
elif cmd=='hunt':
 if a.legacy_v037 and not args:
  name,node=resource_take('game');available=available_weapons();weapon=max(available,key=lambda k:WEAPONS[k][0],default=None)
  chance=WEAPONS[weapon][0] if weapon else .15
  if weapon in BOWS:
   v=shoot_arrow()
   if v is not None:ground().setdefault('arrow',[]).append(v)
  if r.random()<chance:
   if weapon:wear(weapon,1)
   resource_mark(name,node);species=r.choice(['capybara','tapir','peccary','armadillo']);species=armadillo_species(r) if species=='armadillo' else species
   c.setdefault('carcasses',[]).append({'species':species,'expires':s['time']+20});print('尸体',species,'使用 butcher')
  else:print('失败')
  h=2
 else:h=hunt_action(args,r)
elif cmd in ('fish','fight','flee'):
 if cmd=='fish' and not seasonal_water():die('需要河流')
 if cmd=='fish':name,node=resource_take('fish')
 if cmd=='flee':
  s.pop('poison_threat',None)
  if s['enemy']=='phantom':
   armor_hit(r.choice(LIMBS),'bleed',10);print('逃离人影时受到真实攻击。');s['phantom_cooldown_until']=s['time']+2
  s['enemy']=None;t['energy']-=12;h=1
 else:
  if cmd=='fight' and not s['enemy']:die('无敌人')
  available=available_weapons(combat=cmd=='fight')
  if cmd=='fight' and i in BOWS and has(i):require_bow_energy()
  if cmd=='fight' and i and i!='fist' and i not in available:die('指定武器不可用')
  weapon=(None if i=='fist' else i) if cmd=='fight' and i else max(available,key=combat_hit,default=None)
  chance=combat_hit(weapon) if weapon else .15
  if cmd=='fish' and has('four_pronged_spear'):weapon='four_pronged_spear';chance=.85
  if weapon:
   if weapon in BOWS:
    v=shoot_arrow()
    if v is not None:ground().setdefault('arrow',[]).append(v)
  hit=r.random()<chance
  if weapon and hit:wear(weapon,1)
  if cmd=='fight' and s['enemy']=='phantom':
   if hit:
    print('人影在受到一次有效攻击后消散，没有战利品。');s['enemy']=None;s['phantom_cooldown_until']=s['time']+2;t['sanity']=min(100,t['sanity']+5)
   else:
    print('攻击落空，人影反击！');armor_hit(r.choice(LIMBS),'bleed',10)
   h=.1
  elif hit:
   if cmd=='fish':resource_mark(name,node);produce({'fish':r.randint(1,2)})
   elif s['enemy']=='anteater':
    c.setdefault('carcasses',[]).append({'species':'anteater','expires':s['time']+20});print('尸体 anteater 使用 butcher')
   print('成功')
  else:print('失败');
  if cmd=='fight' and s['enemy'] not in ('phantom',None):
   if r.random()>.4:armor_hit(r.choice(LIMBS),'bleed',10)
   s['enemy']=None
  if cmd!='fight' or h!=.1:h=2
elif cmd=='torch':
 if not has('torch') or not any(has(k) for k in FIRETOOLS-{'plank'}):die('需要火把和取火器')
 tinder_take(i or next((k for k in sorted(TINDER) if has(k)),'tinder'));tool_use([(FIRETOOLS-{'plank'},5)]);wear('torch',3);s['torch_until']=s['time']+3
elif cmd in ('queen','ants'):
 target='hive' if cmd=='queen' else 'anthill'
 name,node=resource_take(target)
 armed=all(s.get('equipped_armor',{}).get(l,{}).get('durability',0)>0 for l in ('left_arm','right_arm'))
 if s['time']<s.get('torch_until',0):produce({'queen_bee' if cmd=='queen' else 'ants':1});print('火把驱散蜂群/蚁群，采集成功')
 elif armed:produce({'queen_bee' if cmd=='queen' else 'ants':1});print('护甲挡住蛰伤，挥手驱赶，行动受扰');h=1.5
 else:s['wounds'].append({'limb':r.choice(['left_arm','right_arm']),'type':'rash'});t['sanity']-=5;print('被蛰伤')
 resource_mark(name,node)
 if cmd=='ants' and difficulty()['predators'] and r.random()<.2:s['enemy']='anteater'
elif cmd=='colonize':
 if not c.get('beehive') or c.get('queen'):die('需要空蜂箱')
 take('queen_bee');c['queen']=True
elif cmd=='collect_nest':
 q=site_at(i)
 if 'parrot_nest' not in q['buildings']:die('该地块没有鹦鹉窝')
 left=q['nest_ready_at']-s['time']
 if left>0:die('还要等 %.1f 游戏小时'%left)
 produce({'bird_egg':1,'feather':2})
 q['nest_ready_at']=s['time']+PARROT_NEST_HOURS;h=.15
elif cmd=='honey':
 if not c.get('beehive') or c.get('honey',0)<1:die('蜂蜜未成熟')
 if s['time']>=s.get('torch_until',0):die('先点燃火把')
 c['honey']-=1;add('honey')
elif cmd=='capture':
 if i not in CAPTURABLE or len(args)!=1:die('指定动物：'+', '.join(sorted(CAPTURABLE)))
 if a.legacy_v037:
  if not c.get('pen'):die('本地需要围栏')
  if pen_slots(c)>=6:die('围栏已满')
 elif live_capture(c):die('此处已有一只待处理的活捉动物')
 if not has('blowpipe'):die('需要吹箭筒')
 name,node=resource_take('game');pay({'dart':1,'rope':1} if a.legacy_v037 else {'dart':1})
 if r.random()<.8:
  resource_mark(name,node)
  if a.legacy_v037:
   c.setdefault('animals',[]).append({'species':armadillo_species(r) if i=='armadillo' else i,'sex':r.choice(['M','F']),'food':80.,'water':80.,'trust':0.,'age':72.});print('捕获成功')
  else:
   z=create_live_capture(c,i,r);print('吹箭放倒了动物：',animal_label(z),'；三小时内用 tie_animal 捆住')
 else:print('动物逃走')
elif cmd in ('tie_animal','carry_animal','pen_animal','untie_animal','drop_animal','whistle'):
 animal_handling(cmd,args,c)
elif cmd=='leaf_pile':
 if i not in ('palm_leaf','banana_leaf'):die('指定棕榈叶或香蕉叶')
 take(i);produce({'small_leaf_pile':1})
elif cmd in ('feed','water_animals','clean','breed','pet','name_animal'):
 animals=c.get('animals',[])
 if cmd=='clean':
  n=int(c.get('dung',0));c['dung']=0
  if n:add('animal_dung',n)
 elif cmd=='breed':die('繁殖自动发生，需同种成年异性，信任95%，其中一只100%')
 elif cmd in ('feed','water_animals'):
  if cmd=='feed':
   if not c.get('trough') or i not in FEED:die('需要食槽和有效饲料')
   take(i);c['feedstock']=min(100,c.get('feedstock',0)+FEED[i])
  else:feed_water_trough(c,args)
 else:
  if not i.isdigit() or int(i)>=len(animals):die('指定动物编号，从0开始')
  z=animals[int(i)]
  if z.get('bound'):die('先解绳')
  if z['trust']<50:die('信任不足')
  if cmd=='pet':
   if s['time']-z.get('last_pet',-100)<4:die('抚摸冷却中')
   z['last_pet']=s['time'];z['trust']=min(100,z['trust']+2);t['sanity']=min(100,t['sanity']+10)
  else:
   if len(args)<2:die('指定名字')
   z['name']=' '.join(args[1:])
elif cmd=='plant':
 crop=i or 'banana'
 if crop not in CROPS:die('未知作物，使用 crops')
 spec=CROPS[crop];q=getplot(c,args[1] if len(args)>1 else '0')
 if q['box']!=spec[1] or q['crop'] or not q['tilled']:die('需要合适的空种植箱及翻土')
 take(spec[0]);q.update(crop=crop,growth=0,repeat=False,growth_goal=spec[4])
elif cmd=='harvest':
 q=getplot(c,i or '0')
 if not q['crop']:die('未种植')
 spec=CROPS[q['crop']];goal=crop_goal(q)
 if q['growth']<goal:die('未成熟')
 if not add(spec[2],spec[3]):die('背包满')
 print('收获',spec[2],spec[3]);q['growth']=0
 if spec[5]:q.update(repeat=True,growth_goal=spec[5])
 else:
  q.update(crop=None,repeat=False,tilled=False)
  q.pop('growth_goal',None)
elif cmd=='till':
 q=getplot(c,i or '0')
 if q['crop']:die('先收获作物')
 if q['tilled']:die('已翻土')
 q['tilled']=True;s['dirt']=min(5,s['dirt']+1)
elif cmd=='checktrap':
 if not c.get('trap') or s['time']-c.get('checked',0)<12:die('需要陷阱且间隔12小时')
 c['checked']=s['time'];ready=[j for j,left in local_resource('game') if left<=1e-8]
 if ready and r.random()<.6 and add('raw_meat',2):resource_mark('game',ready[0]);print('捕获')
 else:print('空')
elif cmd in ('drop','stash','retrieve'):
 if cmd=='drop':
  if i in CAPACITY and (len(args)<2 or args[1]=='ground'):
   n=int(args[2]) if len(args)>2 else 1
   if n<1 or not has(i,n):die('数量不足')
   for _ in range(n):new_vessel(i,'ground')
   tick(.1);save();status();raise SystemExit
  n=int(args[2]) if len(args)>2 else 1
  if n<1 or not has(i,n):die('数量不足')
  vals=source(i)[i][:n]
  if len(args)>1 and args[1]!='ground':
   q=site_at(args[1])
   if q['buildings'] or q.get('project') or q['terrain']!='empty':die('只能放在空地')
   dest=q.setdefault('objects',{})
  else:dest=ground()
  dest.setdefault(i,[]).extend(vals);take(i,n)
 else:
  b=args[1] if len(args)>1 else next((b for b in [*RACKS,'chest'] if c.get(b) and accepts(b,i)),None)
  n=int(args[2]) if len(args)>2 else 1
  if n<1 or not b or not c.get(b) or not accepts(b,i):die('指定合适的储物设施及数量')
  if b=='cargo_elevator':
   q=next(q for q in local_sites() if b in q['buildings'])
   if bool(q.get('cargo_up'))!=(c.get('elevated')==local_sites().index(q)):die('载物平台在另一层，先使用 elevator 地块编号')
  stock=bins(c).setdefault(b,{})
  if cmd=='stash':
   if not has(i,n) or not room(b,stock,i,n):die('数量不足或设施容量不足')
   stock.setdefault(i,[]).extend(source(i)[i][:n]);take(i,n)
  else:
   v=stock.get(i,[])
   if len(v)<n or not receive(i,v[:n]):die('库存不足或背包/双手已满')
   del v[:n]
 h=.1
else:die('未知命令，使用 help')
if s.get('hunt_active') and not hunt_state():s.pop('hunt_active',None)
tick(h)
save();status()
