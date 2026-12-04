exec(open('/home/claude/kopdes/mock/gen360.py').read().split("order=chip(")[0])
def px(x,y,w,h,c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def building(sky1,sky2,sun,night=False):
    win='#ffd970' if night else '#9fd3f0'
    g=f'<svg viewBox="0 0 120 90" style="width:100%;height:auto;display:block"><defs><linearGradient id="sk{sky1[1:]}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky1}"/><stop offset="1" stop-color="{sky2}"/></linearGradient></defs>'
    g+=f'<rect width="120" height="90" fill="url(#sk{sky1[1:]})"/>'
    g+=f'<circle cx="96" cy="16" r="7" fill="{sun}"/>'
    if night: g+=''.join(px(x,y,1,1,'#fff') for x,y in [(10,8),(24,14),(40,6),(58,12),(72,5),(110,22),(6,26),(84,30)])
    else: g+=px(14,12,14,3,'#fff')+px(17,10,8,2,'#fff')
    # hills + palms
    g+=f'<path d="M0 58 Q20 46 40 56 T80 54 T120 52 V90 H0Z" fill="{"#2f5a3a" if night else "#7cc46a"}"/>'
    g+=px(6,40,2,22,'#6b4a2a')+f'<path d="M7 40 l-7 3 M7 40 l7 3 M7 40 l-5 -4 M7 40 l5 -4" stroke="{"#24452c" if night else "#3f8f3a"}" stroke-width="2.4"/>'
    g+=px(110,42,2,20,'#6b4a2a')+f'<path d="M111 42 l-7 3 M111 42 l7 3 M111 42 l-5 -4 M111 42 l5 -4" stroke="{"#24452c" if night else "#3f8f3a"}" stroke-width="2.4"/>'
    # building
    g+=px(22,40,76,34,'#f4e3c3')+px(22,40,76,1,'#2a1a0e')+px(22,73,76,1,'#2a1a0e')+px(22,40,1,34,'#2a1a0e')+px(97,40,1,34,'#2a1a0e')
    g+='<path d="M16 41 L60 24 L104 41 Z" fill="#b8402a" stroke="#2a1a0e" stroke-width="1"/>'
    g+=px(28,32,64,9,'#d6262f')+px(28,36.5,64,4.5,'#fff')+'<rect x="28" y="32" width="64" height="9" fill="none" stroke="#2a1a0e" stroke-width="1"/>'
    g+='<text x="60" y="36" font-family="Pixelify Sans,monospace" font-size="3.6" fill="#fff" text-anchor="middle" font-weight="700">KOPDES MERAH PUTIH</text><text x="60" y="40" font-family="Pixelify Sans,monospace" font-size="2.6" fill="#8f1420" text-anchor="middle">Desa Sukamundur</text>'
    g+=px(52,52,16,22,'#6b4a2a')+'<rect x="52" y="52" width="16" height="22" fill="none" stroke="#2a1a0e"/>'+px(60,52,0.6,22,'#2a1a0e')
    for x in (28,74):
        g+=px(x,48,18,14,win)+f'<rect x="{x}" y="48" width="18" height="14" fill="none" stroke="#2a1a0e"/>'+px(x+8.7,48,0.6,14,'#2a1a0e')
    # awning stripes
    for i in range(10): g+=px(24+i*7.2,44,3.6,3,'#d6262f')
    g+=px(0,74,120,16,'#c9a06a' if not night else '#6b5338')+px(0,74,120,1,'#2a1a0e')
    # sacks & jerry cans
    g+=px(26,66,6,8,'#efe6d0')+'<rect x="26" y="66" width="6" height="8" fill="none" stroke="#2a1a0e" stroke-width=".6"/>'+px(33,68,5,6,'#efe6d0')+'<rect x="33" y="68" width="5" height="6" fill="none" stroke="#2a1a0e" stroke-width=".6"/>'
    g+=px(84,66,4,8,'#f2b933')+px(89,66,4,8,'#f2b933')+'<rect x="84" y="66" width="9" height="8" fill="none" stroke="#2a1a0e" stroke-width=".6"/>'
    return g+'</svg>'
TITLE=lambda c1='#fff',sh='#d6262f':f'''<div style="text-align:center;line-height:.92">
<div class="px" style="font-size:20px;color:{c1};letter-spacing:3px;text-shadow:2px 2px 0 #2a1a0e">KOPDES</div>
<div class="px" style="font-size:44px;color:#ffd34d;-webkit-text-stroke:2px #2a1a0e;text-shadow:3px 3px 0 #2a1a0e,0 0 0 {sh}">MANAGER</div>
<div class="px" style="font-size:30px;color:#fff;-webkit-text-stroke:2px #2a1a0e;text-shadow:3px 3px 0 {sh}">STORY</div></div>'''
def people(keys,h=70): return '<div style="position:absolute;left:0;right:0;bottom:4px;display:flex;justify-content:center;align-items:flex-end;gap:10px">'+''.join(sp(V[k],int(h*.8),h) for k in keys)+'</div>'
def btn(t,sub,bg,dis=False):
    st=f'background:{"#b9ab95" if dis else bg};color:{"#6e5f4b" if dis else "#fff"};min-height:56px;font-size:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;line-height:1.1'
    return f'<button class="btn" style="{st}" {"disabled" if dis else ""}><span class="px">{t}</span>{f"<small style=\"font:600 13px Baloo 2,sans-serif;opacity:.9\">{sub}</small>" if sub else ""}</button>'
def cover(sky1,sky2,sun,night,people_keys,btns,tag,extra=''):
    return f'''<div style="position:relative;flex:1;min-height:0;overflow:hidden">
<div style="position:absolute;inset:0;background:{sky1}"></div><div style="position:absolute;left:-25%;width:150%;bottom:-20px">{building(sky1,sky2,sun,night)}</div>
<div style="position:absolute;left:0;right:0;top:26px">{TITLE()}</div>
<div class="px" style="position:absolute;left:0;right:0;top:142px;text-align:center;font-size:13px;color:{'#ffe9a8' if night else '#2a1a0e'}">{tag}</div>
{people(people_keys)}{extra}</div>
<div style="flex:none;background:#3a2414;border-top:3px solid #2a1a0e;padding:14px 16px 10px;display:flex;flex-direction:column;gap:10px">{btns}
<div style="display:flex;justify-content:space-between;font:500 11px 'Pixelify Sans',monospace;color:#c9b08a"><span>v0.1 prototipe</span><span>Pengaturan</span></div></div>'''
SAVE='Hari 7 · Kas Kopdes 1,2jt'
E={}
E['Cover-A.dc.html']=('Cover A: siang, ada simpanan',cover('#8fd0ff','#d8f0ff','#fff3a8',False,['tejo','kades','gilang'],btn('Lanjutkan',SAVE,'#2f9a4f')+btn('Mulai Baru','','#d6262f'),'30 hari jadi manajer koperasi desa'))
E['Cover-B.dc.html']=('Cover B: siang, belum ada simpanan',cover('#8fd0ff','#d8f0ff','#fff3a8',False,['tejo','kades','gilang'],btn('Mulai Baru','','#d6262f')+btn('Lanjutkan','Belum ada simpanan','#2f9a4f',True),'30 hari jadi manajer koperasi desa'))
E['Cover-C.dc.html']=('Cover C: senja, varian',cover('#f08a5d','#ffd08a','#fff0c0',False,['yati','rini','anton','imas'],btn('Lanjutkan',SAVE,'#2f9a4f')+btn('Mulai Baru','','#d6262f'),'Satu kopdes. Banyak godaan.'))
CONF='''<div style="position:absolute;inset:0;background:rgba(42,26,14,.55);display:flex;align-items:center;justify-content:center;padding:18px;z-index:3">
<div style="background:#fffaf0;border-radius:4px;box-shadow:0 0 0 3px #2a1a0e,4px 4px 0 3px rgba(0,0,0,.25);padding:14px;display:flex;flex-direction:column;gap:10px">
<b class="px" style="font-size:18px">Mulai dari hari 1?</b>
<div style="font-size:15px;line-height:1.35">Simpanan lama (Hari 7 · Kas Kopdes 1,2jt) akan ditimpa. Bu Tejo pasti tetap ingat kamu.</div>
<button class="btn" style="background:#d6262f;min-height:48px;font-size:17px">Ya, mulai baru</button>
<button class="btn" style="background:#efe6d0;color:#2a1a0e;min-height:44px;font-size:16px">Batal</button></div></div>'''
E['Cover-D.dc.html']=('Cover: konfirmasi Mulai Baru',cover('#8fd0ff','#d8f0ff','#fff3a8',False,['tejo','kades','gilang'],btn('Lanjutkan',SAVE,'#2f9a4f')+btn('Mulai Baru','','#d6262f'),'30 hari jadi manajer koperasi desa').replace('</div>\n<div style="flex:none;background:#3a2414','</div>\n<div style="flex:none;background:#3a2414',1)+CONF)
cv=json.load(open(P+'canvas.json'))
for i,(p,(t,bd)) in enumerate(E.items()):
    c=wrap(t,bd);x=c[c.index('<x-dc>'):c.index('</x-dc>')];assert x.count('<div')==x.count('</div>'),p
    open(P+p,'w').write(c)
    cv['boards'][p]={'x':i*440,'y':10960,'w':360,'h':640,'title':t}
    if p not in cv['order']:cv['order'].append(p)
cv['notes']['t10']={'x':0,'y':10700,'text':'Layar depan (cover): Kopdes Manager Story','kind':'title1','maxW':1680}
open(P+'canvas.json','w').write(json.dumps(cv,ensure_ascii=False))
print('ok')
