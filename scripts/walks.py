"""A Day Out, issue 001. The dotted line records reading order only."""

BIKE = '''<svg class="bike" viewBox="0 0 220 90" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
<path stroke-dasharray="3 7" d="M1 75 Q32 60 51 73 T95 73"/>
<path d="M124 57c-2 30-45 28-44-1s43-29 44 1zm77-4c2 30-42 32-44 4s42-34 44-4zM102 57l24-30 12 31-36-1 24-30 41-6-29 37m41-3-16-46 11-4q12 3 0 9m-48 13-4-10m-9 1 17-2m7 42 9 9 6-1m-20-8a6 6 0 1 0 12 0 6 6 0 1 0-12 0M79 31l30-2 11 6M90 30l12 26"/>
</svg>'''


def widths(key):
    if key == 7340:
        return (160, 320, 440)
    if key in (7402, 7420):
        return (480, 760, 1080)
    if key == 7359:
        return (400, 640, 820)
    return (360, 540, 760)


def render(detail, assets, english):
    def t(zh, en):
        return en if english else zh

    src = assets+'assets/walks/'
    def photo(key, zh, en, eager=False):
        variants = widths(key)
        candidates = ', '.join(f'{src}{key}-{w}.webp {w}w' for w in variants)
        if key == 7402:
            sizes = '(max-width:760px) 90vw, min(55vw, 710px)'
        elif key == 7340:
            sizes = '(max-width:760px) 24vw, min(15vw, 190px)'
        elif key in (7359,7420):
            sizes = 'auto, (max-width:760px) 90vw, min(55vw, 720px)'
        else:
            sizes = 'auto, (max-width:760px) 46vw, min(34vw, 460px)'
        height = 300 if key in (7402,7599,7621,7645) else 400
        loading = 'loading="eager"' if eager else 'loading="lazy"'
        if key == 7402:
            loading += ' fetchpriority="high"'
        return (f'<img src="{src}{key}-{variants[1]}.webp" srcset="{candidates}" '
                f'sizes="{sizes}" width="{variants[-1]}" height="{round(variants[-1]*height/300)}" '
                f'alt="{t(zh,en)}" {loading} decoding="{"auto" if eager else "async"}">')

    name = t('一日溜达','A Day Out')
    title = t('法源寺没开门','Fayuan Temple Was Closed')
    intro = t('带上相机、纸笔和几个朋友，出门溜达一天。','A camera, a sketchbook, a few friends and a day to wander.')
    date = t('北京 · 西城','Xicheng, Beijing')+'　/　2024.07.16'
    cover = photo(7402,'两人背着包走过北京街头','Two friends walking in Beijing',True)
    notice = photo(7340,'法源寺门口的暂停开放通告','Closure notice at Fayuan Temple',True)
    collage = f'<div class="w-photo">{cover}<div class="w-print">{notice}</div></div>'
    if not detail:
        return name, intro, f'''
<main id="main" class="wrap walk">
<header class="w-head"><h1>{name}<i>。</i></h1><p>{intro}</p>{BIKE}</header>
<a class="w-index" href="fayuan/index.html">{collage}
<div><small>№ 001　 /　 {date}</small><h2>{title}</h2>
<p>{t('寺门上贴了张通告。四个人拐进了胡同。','A note on the temple gate. Four friends take a turn into the hutongs.')}</p>
<b>{t('翻开这一天','Open the journal')}　↗</b></div></a></main>'''

    lead = t('七月十六日，法源寺修缮，暂停开放。四个人在门口读完通告，先去吃了顿饭。','On July 16, Fayuan Temple was closed for repairs. Four friends read the notice on the gate and went for lunch.')
    stops = [('lunch',t('一桌菜','Lunch')),('lane',t('胡同拾物','Hutong finds')),
             ('draw',t('画几笔','Sketching')),('ride',t('骑车去','By bike'))]
    icons = {
        'lunch': 'M4 21 Q22 24 42 21 Q37 39 23 39 Q10 39 4 21 Z M16 41 H31 M19 19 L40 3 M26 19 L45 6 M9 19 Q14 10 23 17',
        'lane': 'M10 16 Q0 10 8 5 Q15 2 17 10 Q23 7 30 10 Q34 1 41 6 Q47 13 37 17 C50 47 0 48 10 16 Z M17 21 v2 M30 21 v2 M21 27 h5 l-2 2 Z M18 31 q6 5 11 0',
        'draw': 'M4 11 L25 6 L40 33 L18 41 Z M9 10 L23 39 M22 26 L38 3 L43 7 L26 29 L20 31 Z M36 7 L40 10',
        'ride': 'M18 30 a8 8 0 1 1 -16 0 a8 8 0 1 1 16 0 M46 30 a8 8 0 1 1 -16 0 a8 8 0 1 1 16 0 M10 30 L18 17 L23 30 Z M18 17 L34 15 L23 30 M38 30 L32 8 H38 M18 17 L16 11 M12 11 H20'
    }
    links = ''.join(f'<a href="#{key}"><svg viewBox="0 0 48 46" aria-hidden="true"><path d="{icons[key]}"></path></svg><em>0{i}</em>{label}</a>' for i,(key,label) in enumerate(stops,1))
    finds = [(7367,'搭车的大熊','A bear hitching a ride'),(7383,'107 号','No. 107'),(7385,'墙角的邻居','Corner neighbours'),
             (7368,'并排坐','Side by side'),(7478,'各坐各的','Each to their own'),(7481,'树荫下的空位','A seat in the shade')]
    cabinet = ''.join(f'<figure>{photo(n,z,e)}<figcaption>{t(z,e)}</figcaption></figure>' for n,z,e in finds)
    return title, lead, f'''
<main id="main" class="wrap walk">
<section class="w-cover">
<div><small><a href="../index.html">{name}</a>　 /　 № 001</small>
<h1>{t('法源寺<br>没开门','Fayuan Temple<br>Was Closed')}<i>。</i></h1>
<small>{date}</small><p>{lead}</p>
<a class="w-next" href="#route">{t('跟着走','Follow along')}　↓</a>{BIKE}</div>
{collage}</section>
<nav id="route" class="w-route" aria-label="{t('故事索引','Story index')}">
<small>{t('这一天的四站 · 顺序示意','Four stops · Story order')}</small>
<svg viewBox="0 0 1000 130" preserveAspectRatio="none" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="6 6" d="M0 73 Q80 18 125 45 C320 112 240 15 375 87 S485 16 550 21 C630 35 520 105 625 45 S800 132 875 87 T1000 20"/></svg>{links}</nav>
<section id="lunch" class="w-pair">
<div><small>01　/　11:52</small><h2>{t('先吃饭。','Lunch first.')}</h2>
<p>{t('菜上齐了，先拍一张。低头再看，牛皮纸上也多了一盘菜。','A photograph before the first bite. On the kraft paper, one more dish appears.')}</p>
{photo(7599,'纸上的菜和桌上的菜','Lunch on paper and on the table')}</div>
{photo(7359,'一桌午饭','The lunch table')}</section>
<section id="lane"><small>02　/　13:17</small><h2>{t('胡同里的收藏','Hutong finds')}</h2>
<p>{t('一只大熊搭着三轮车。门牌往下看，还有两位小邻居。再往前走，光是椅子，就凑了三组。','A bear hitches a ride. Two tiny neighbours live by a doorway. By the end of the walk, three portraits of chairs.')}</p>
<div class="w-grid">{cabinet}</div></section>
<section id="draw" class="w-draw"><div><small>03　/　14:07</small>
<h2>{t('把街景装进本子里','The street, on paper')}</h2>
<p>{t('画完，举起来，和眼前的楼对一对。','Hold the drawing up to the building. How close did we get?')}</p></div>
<div class="w-film"><video controls muted playsinline preload="none" poster="{src}draw.jpg" src="{src}draw.mp4" aria-label="{t('现场速写','Sketching on location')}"></video>
{photo(7621,'圆弧建筑和手绘速写','A curved facade and its sketch')}{photo(7645,'速写本与实景同框','A drawing held up to the street')}</div></section>
<section id="ride"><small>04　/　{t('下午','Afternoon')}</small><h2>{t('换辆车，接着逛。','On two wheels.')}</h2>
<div class="w-ride">{photo(7420,'一起骑车的背影','Friends riding away')}{photo(7378,'举起相机的同行者','A friend behind the camera')}</div></section>
<div class="w-end">{BIKE}<h2>{t('法源寺，下次再去。','Next time, Fayuan Temple.')}</h2>
<a class="w-next" href="../index.html">←　{name}</a></div></main>'''
