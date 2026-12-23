"""Tuscany and Sicily: supplied photographs, with visually checked descriptions."""
from pathlib import Path

SOURCE_FOLDER = '素材/托斯卡纳与西西里'
# Source order is an archive sequence, not a claim about travel chronology.
SCENES = [
(3066,'树影掠过的沿途画面，叠有 Toscana 字样。','Passing trees with the word Toscana over the photograph.'),
(3067,'隔着车窗看沿途的丘陵与田地。','Hills and fields seen through a car window.'),
(3068,'道路伸向山坡，蓝天上散着白云。','A road leading towards a hillside beneath scattered clouds.'),
(3072,'俯看街角的货车、行人与狗。','A van, a pedestrian and a dog at a street corner, seen from above.'),
(3073,'一个人抱着大束白花走上石阶。','A person carrying a large arrangement of white flowers up stone steps.'),
(3074,'咖啡馆里，吧台后忙碌的人。','A person working behind a café counter.'),
(3075,'木窗与暖色灯光围起的咖啡馆。','A café interior with wooden windows and warm lighting.'),
(3076,'街边桌上的咖啡与经过的人。','Coffee on a pavement table, with people passing in the street.'),
(3077,'街边摊位前，一位老人停在路上。','An older man standing near a street stall.'),
(3078,'街头墙面上一排彩色人物壁画。','A row of colourful portraits painted on a street wall.'),
(3079,'散放在地面的旧照片与纸张。','Old photographs and loose papers spread on the ground.'),
(3080,'停放的摩托车旁，一群人站在一起。','A group of people beside parked motorcycles.'),
(3082,'门廊与街道，画面叠有 ROME 字样。','A doorway and street with the word ROME over the photograph.'),
(3083,'两个人在街边门口一起看纸上的内容。','Two people looking at a sheet of paper outside a doorway.'),
(3085,'摊位上的红色果实与摊主。','Red fruit piled in front of a stallholder.'),
(3086,'从下方仰看雕像与停在上面的鸟。','A statue and birds perched on it, seen from below.'),
(3087,'一双手正在为披萨铺上配料。','Hands adding toppings to a pizza.'),
(3088,'人群里，一个孩子拿着冰淇淋。','A child holding an ice cream among a crowd.'),
(3089,'海边停着汽车，远处是山。','Parked cars along the waterfront, with a mountain in the distance.'),
(3090,'石板路与金属架旁的几只猫。','Cats beside metal frames on a paved street.'),
(3091,'从楼宇之间仰望一小片蓝天。','A patch of blue sky framed by buildings.'),
(3092,'车窗外，田地与山坡横向展开。','Fields and a hillside passing beyond a car window.'),
(3093,'田野边的一块转向路牌。','A bend sign beside fields beneath a blue sky.'),
(3094,'车窗外掠过的树枝与远处建筑。','Branches passing in front of distant buildings.'),
(3095,'老房子、停靠的汽车与街道尽头的海。','Old buildings and parked cars, with the sea at the end of the street.'),
(3096,'弯道通向远处的绿色丘陵。','A bend in the road leading towards green hills.'),
(3097,'石柱遗迹在天空与云层前排开。','Ancient stone columns beneath a sky full of clouds.'),
(3098,'从高处望向田野、道路与远方的海。','Fields, roads and the distant sea seen from above.'),
(3099,'街上行人与黑狗从路口经过。','A pedestrian and a black dog passing a street corner.'),
(3100,'金色背景上的马赛克人物。','A mosaic figure against a gold background.'),
(3101,'装饰繁复的教堂拱顶与内部空间。','Decorated church vaults and the interior below them.'),
(3102,'从店内向外看站在门边的人。','A person standing by a doorway, seen from inside.'),
(3103,'室内陈列的旧物、书刊与摆设。','Books, objects and decorations displayed in an interior.'),
(3104,'骑车人经过一扇高大的木门。','A cyclist passing a tall wooden door.'),
(3105,'港口里停泊的帆船与桅杆。','Sailing boats and their masts in a harbour.'),
(3106,'教堂石墙与门口经过的汽车。','A car passing a stone church façade.'),
(3110,'从低处看狭窄街巷中的人。','People in a narrow street, photographed from a low viewpoint.'),
(3111,'近看雕塑的手与身体。','A close view of a sculpture’s hand and body.'),
(3113,'街道上骑自行车的老人。','An older cyclist in a city street.'),
(3114,'一位画者正在纸板上作画。','An artist drawing on a board.'),
(3115,'广场上停留的人与周围建筑。','People pausing in a square surrounded by buildings.'),
(3116,'戴帽子的人坐在石墙与喷泉旁。','A man in a cap seated beside stonework and a fountain.'),
(3117,'街边咖啡座上的人，桌旁卧着一只狗。','People at pavement café tables, with a dog beside them.'),
(3118,'绘画、雕塑与石材组成的室内装饰。','An interior detail combining paintings, sculpture and stonework.'),
(3119,'一位行人走过停着自行车的广场。','A pedestrian crossing a square with parked bicycles.'),
(3120,'楼宇之间露出的佛罗伦萨大教堂穹顶。','The dome of Florence Cathedral seen between buildings.'),
(3121,'街角石阶上坐着的人。','A person seated on stone steps at a street corner.'),
(3122,'墙上的小龛与停靠的自行车。','A small wall shrine above a parked bicycle.'),
(3123,'旧书刊摊上陈列的杂志与印刷品。','Magazines and printed matter at a second-hand stall.'),
(3124,'教堂中的黑白立柱与拼花地面。','Striped church columns and a patterned stone floor.'),
(3125,'没有屋顶的石墙之间，人们正在参观。','Visitors between the stone walls of a roofless building.'),
(3126,'几个人穿着带有纹章的服装站在门口。','People in heraldic dress standing outside a doorway.'),
(3127,'举着黄色旗帜的人走过街巷。','People carrying yellow flags through a street.'),
(3128,'一张带着邮票图案的纸被举在画面前。','A sheet bearing a stamp image held in front of the camera.'),
(3129,'丝柏、橄榄树与远处的农庄。','Cypresses, olive trees and a farmhouse.'),
(3130,'石拱与墙面上的浮雕细节。','Carved details on a stone arch and wall.'),
(3131,'石柱边风化的动物雕刻。','A weathered animal carving beside a stone column.'),
(3132,'田野中的农舍与通向它的土路。','A farmhouse in open fields, approached by a dirt track.'),
(3133,'田地边，细长的丝柏排列成线。','A line of slender cypresses beside an open field.'),
(3134,'一匹白马低头在树边吃草。','A white horse grazing beside trees.'),
(3135,'草地上一匹朝向镜头的白马。','A white horse facing the camera in a grassy enclosure.'),
(3136,'水流沿着层层浅色岩石落下。','Water cascading over pale rock terraces.'),
(3137,'一个人牵着一群狗走过街边。','A person walking a group of dogs along a street.'),
(3138,'墙面上狮子形状的雕刻。','A carved lion’s head on a wall.'),
(3139,'从高处俯看夜色中的街道与车辆。','A street and vehicles seen from above at night.'),
(3140,'斗兽场前，一位穿蓝色裙子的人回头看。','A person in a blue dress looking back in front of the Colosseum.'),
(3141,'街上低头看手中东西的人与来往行人。','A man looking down at something in his hands as people pass.'),
(3142,'城市街道上一辆装甲车。','An armoured vehicle in a city street.'),
(3143,'石板路上站着的幼童。','A young child standing on a paved street.'),
(3144,'一个人坐在停靠街边的浅色踏板车上。','A person seated on a pale scooter beside the street.'),
(3145,'方尖碑、喷泉与柱廊建筑的黑白画面。','A black-and-white photograph of an obelisk, fountain and columned building.'),
(3151,'鱼摊上摆放的鱼与长长的鱼喙。','Fish displayed on a market stall, including a long bill.'),
]

def key(number):
    return f'italy-{number}'

ZH_PROJECT = {
    'slug':'tuscany-sicily', 'title':'托斯卡纳与西西里',
    'subtitle':'沿途的日常', 'author':'LZ', 'kind':'旅行摄影',
    'cover':'italy-cover-zh', 'show_cover':True,
    'intro':'从托斯卡纳的田野到西西里的街巷，镜头在赶路之间停下来。农庄、咖啡馆、菜市场和广场上的人，留下这次意大利旅行的日常片段。',
    'quote':'从田野到街巷，一路走，一路看。',
    'paragraphs':[
        '行程排得很满，路上想看的东西也很多。丘陵间的丝柏、农庄里吃草的马、街边的一杯咖啡，都让人想停下来。',
        '走进教堂，靠近看马赛克与石材的细节；回到街上，继续逛市场、看骑车的人、拍偶然的相遇。照片在远景和近处之间来回，也把一路的好奇留了下来。'
    ],
    'media':[(key(n),f'{i:02d} · {zh}') for i,(n,zh,en) in enumerate(SCENES,1)],
    'source_note':'摄影与旅行记录：LZ。',
    'related':('projects/traveler/','继续看 LZ 的旅行记录')
}
EN_PROJECT = {
    'title':'Tuscany & Sicily', 'subtitle':'Everyday encounters along the way',
    'author':'LZ', 'kind':'Travel photography', 'cover':'italy-cover-en',
    'intro':'From the fields of Tuscany to the streets of Sicily, a busy journey makes room for a closer look. Farmhouses, cafés, markets and people in the squares offer glimpses of everyday life along the way.',
    'quote':'Through fields and streets, looking as we go.',
    'paragraphs':[
        'The itinerary was full, and so was the road. A line of cypresses across a hillside, horses grazing at a farmhouse, coffee beside a street: each gave me a reason to pause.',
        'Inside churches, I moved closer to mosaics and carved stone. Back outside, there were markets to browse, cyclists to watch and passing encounters to photograph. The pictures move between wide views and small details, following whatever caught my eye.'
    ],
    'captions':[f'{i:02d} · {en}' for i,(n,zh,en) in enumerate(SCENES,1)],
    'source_note':'Photographs and travel notes by LZ.',
    'related_label':'More travels with LZ'
}
ALT_ZH = {key(n):zh for n,zh,en in SCENES}
ALT_EN = {key(n):en for n,zh,en in SCENES}
ALT_ZH.update({'italy-cover-zh':'托斯卡纳与西西里中文题图：掠过的树影与原作标题。','italy-cover-en':'托斯卡纳与西西里英文题图：掠过的树影与原作英文标题。'})
ALT_EN.update({'italy-cover-zh':'Chinese title artwork for Tuscany and Sicily over a photograph of passing trees.','italy-cover-en':'English title artwork for Tuscany and Sicily over a photograph of passing trees.'})

def sources(root):
    folder = Path(root) / SOURCE_FOLDER
    result = [('italy-cover-zh',folder/'中文题图.JPG'),('italy-cover-en',folder/'英文题图.JPG')]
    for n,zh,en in SCENES:
        matches = sorted(folder.glob(f'IMG_{n}.*'))
        if len(matches) != 1:
            raise ValueError(f'Expected one source image for IMG_{n}, found {len(matches)}')
        result.append((key(n),matches[0]))
    return result
