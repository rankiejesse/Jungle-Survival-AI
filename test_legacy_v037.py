#!/usr/bin/env python3
"""Offline regression tests for the v0.37 command surface and legacy-shaped saves.
Optional arguments: paths to genuine archived saves; originals are never modified.
The default fixture is synthetic, not a copy of the 4399 live database.
"""
import copy, contextlib, io, json, random, re, runpy, sys, tempfile
from pathlib import Path
GAME=Path(__file__).with_name('jungle.py')
OLD='animal_food animals ants arm_trap armor avoid bag blueprints boil breed bricks build building butcher cancel_blueprint capture carry_rules charcoal checktrap chop clean clear climb collect_cooked collect_job collect_nest collect_seed collect_trap colonize compost_add compost_collect containers cook cook_slot craft crops cross demolish deposit_mud descend difficulty draw_water drink drink_container drop drop_mud dry dry_seed eat eat_cooked eat_rack elevator empty_container equip_armor extinguish feed fertilize fight fill fill_container fill_insects fill_trough filter_water fire fish flee food_timers food_values fuel gate gather ground harvest harvestables help honey hunt hygiene inspect item knock_coconut leaf_pile light locations look map mix mixwater mount_torch move name_animal pet pickup place_container plant plots pottery pour queen recipes recover remove_stump resources retrieve save_checkpoint season seed shelter shower sites skills sleep smelt smoke soup start_dry stash status storage stretch_frog strike_hazard swim take_container take_mud till tool_uses torch treat unequip_armor wait wash water_animals water_plot water_quality'.split()
# Command set extracted from v0.37's commit a66bac0d259a1dd91f06138addb06e0bccc4590e.
source=GAME.read_text()
commands=set(re.findall(r"\bcmd\s*==\s*'([^']+)'",source))
for group in re.findall(r'\bcmd\s+in\s+\(([^)]*)\)',source):commands.update(re.findall(r"'([^']+)'",group))
assert not set(OLD)-commands, set(OLD)-commands
print(f'Command names retained: {len(OLD)}/{len(OLD)}',flush=True)

def fixture():
 # v0.37 state field names, stable old item IDs, numeric vessel IDs and legacy camp records.
 seed=next(n for n in range(100) if random.Random(f'{n}:0').random()<.1)
 coord='46,26'
 buildings=['filter','collector','mud_mixer','water_trough','pen','trough','plot','snare','bed','roof']
 c={b:True for b in buildings}
 c.update(sites=[dict(terrain='empty',buildings=[b],project=None) for b in buildings],rain=4.,mixwater=0.,troughwater=0.,feedstock=0.,dung=0.,plots=[dict(box='plot',crop='banana',soil=20.,fert=60.,growth=1.,repeat=True,tilled=True)],animals=[],armed={'snare':7.},ready_traps={'snare':True},jobs=[],ground={},storage_bins={})
 return dict(difficulty='tourist',difficulty_settings=dict(nutrition=0,sanity=False,tribes=False,predators=False,environment=False,permadeath=False),seed=seed,turn=0,time=8.,x=46,y=26,weather='晴',stats=dict.fromkeys(['health','carb','fat','protein','water','energy','sanity'],100.),bag={'bowl':[-1],'dirty_water':[-1],'water':[-1,-1,-1],'blowpipe':[-81],'dart':[-1],'rope':[-1],'spear':[-71],'stick':[-1]},camps={coord:c},wounds=[],parasites=0,fever=0,dirt=0,seen=[coord],used={},dead=False,enemy=None,starting_areas=True,legacy_resource_cells=[],blueprints_initialized=True,buildings_expanded=True,unlocked=buildings,spawn=[46,26],container_seq=3,containers={'3':dict(item='coconut_bidon',where='bag',coord=coord,site=None,volume=30.,quality='dirty_water',ingredient=None,progress=0.,ready=False)},craft_count=0,craft_types={})

def run(s,cmd,legacy=True,expect_ok=True):
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'save.json';p.write_text(json.dumps(s));before=p.read_bytes()
  out=io.StringIO();argv=sys.argv;code=0
  sys.argv=[str(GAME),'--save',str(p),*(['--legacy-v037'] if legacy else []),*cmd.split()]
  try:
   with contextlib.redirect_stdout(out):
    try:runpy.run_path(str(GAME),run_name='__main__')
    except SystemExit as e:code=e.code or 0
  finally:sys.argv=argv
  assert (code==0)==expect_ok,(cmd,out.getvalue())
  if not expect_ok:assert p.read_bytes()==before,cmd
  return json.loads(p.read_text()),out.getvalue()

def camp(s):return s['camps'][f"{s['x']},{s['y']}"]

checks=[]
def check(name, fn):
 fn();checks.append(name);print('PASS',name,flush=True)

def old_filter():
 s=fixture();a,_=run(s,'filter_water dirty_water');assert len(a['bag']['water'])==4 and not a['bag']['dirty_water'];assert not camp(a).get('filter_intake')
def new_filter():
 s=fixture();a,_=run(s,'filter_water 3 load 10');assert a['containers']['3']['volume']==20;assert camp(a)['filter_intake']['volume']==10;assert len(a['bag']['water'])==3

def old_snare():
 a,_=run(fixture(),'collect_trap snare');assert len(a['bag'].get('raw_meat',[]))==2 and not camp(a).get('live_capture')
def new_snare():
 a,_=run(fixture(),'collect_trap snare',False);assert camp(a)['live_capture']['bound'] and not a['bag'].get('raw_meat')
def old_capture():
 a,_=run(fixture(),'capture capybara');assert len(camp(a)['animals'])==1 and not camp(a).get('live_capture')
def new_capture():
 a,_=run(fixture(),'capture capybara',False);assert camp(a)['live_capture']['species']=='capybara' and not camp(a)['animals']
def old_hunt():
 a,_=run(fixture(),'hunt');assert camp(a).get('carcasses') and not a.get('hunt_active')
def new_hunt():
 a,_=run(fixture(),'hunt',False);assert a.get('hunt_active')
def old_draw():
 a,_=run(fixture(),'draw_water collector');assert len(a['bag']['water'])==4

def old_water():
 s=fixture();a,_=run(s,'water_animals water');assert len(a['bag']['water'])==2 and camp(a)['troughwater']>=25

def new_water():
 a,_=run(fixture(),'water_animals 3 10');assert a['containers']['3']['volume']==20 and camp(a)['trough_dirty']==10

def old_plot():
 a,_=run(fixture(),'water_plot 0 3');assert a['containers']['3']['volume']==20 and camp(a)['plots'][0]['soil']>50

def old_mixer():
 a,_=run(fixture(),'mixwater water');assert len(a['bag']['water'])==2 and camp(a)['mixwater']>=25

def old_checkpoint():
 s=fixture();s['checkpoint']=copy.deepcopy(s);s['dead']=True;a,_=run(s,'recover');assert not a['dead'] and a['containers']['3']==s['containers']['3'];b,_=run(a,'wait 0.1');assert b['time']>a['time']

for f in [old_filter,new_filter,old_snare,new_snare,old_capture,new_capture,old_hunt,new_hunt,old_draw,old_water,new_water,old_plot,old_mixer,old_checkpoint]:check(f.__name__,f)
check('invalid amount leaves save intact',lambda:run(fixture(),'water_animals 3 -1',expect_ok=False))
for filename in sys.argv[1:]:
 s=json.loads(Path(filename).read_text())
 if s.get('dead') or s.get('enemy'):continue
 for cmd in ('status','look','bag','containers','animals','plots','food_timers','skills','sites','resources'):
  check(Path(filename).name+' '+cmd,lambda c=cmd:run(s,c))
 def resume():
  a,_=run(s,'wait 0.1');assert a['seed']==s['seed'] and (a['x'],a['y'])==(s['x'],s['y']) and a['time']>s['time'];assert set(s.get('containers',{}))<=set(a.get('containers',{}));assert set(s['camps'])<=set(a['camps']);run(a,'status')
 check(Path(filename).name+' advance + reload',resume)
print('Passed',len(checks),'runtime checks')
