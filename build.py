#!/usr/bin/env python3
"""python3 build.py  ← يبني الموقع كله من data.json ومجلد images"""
import json,html,os
from pathlib import Path
os.chdir(Path(__file__).parent)
D=json.loads(Path('data.json').read_text('utf-8'))
known={i['file'] for i in D['items']}
for f in sorted(Path('.').iterdir()):   # أي صورة جديدة تدخل لوحدها
    if f.name not in('logo.png','og.jpg') and f.suffix.lower() in('.png','.jpg','.jpeg','.webp') and f.name not in known:
        D['items'].append({'file':f.name,'title':f.stem,'color':'#1c1c2b'})
e=html.escape;U=D['url'].rstrip('/');N=e(D['name'])
def page(title,path,img,body,root,color='#f6f7f8'):
    t=e(title);d='صور بجودتها الأصلية للتحميل والطباعة'
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title>
<meta name="description" content="{d}"><meta name="theme-color" content="{color}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{N}">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:url" content="{U}/{path}"><meta property="og:image" content="{U}/{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}logo.png"><link rel="apple-touch-icon" href="{root}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css"></head><body>
<header><a href="{root}index.html"><img src="{root}logo.png" alt=""><b dir="ltr">{N}</b></a>
<button data-share="{U}/{path}">شارك</button></header>{body}
<footer>التنزيل بيديك نفس الملف من غير ضغط. زرار «شارك» بيبعت رابط الصفحة.</footer>
<dialog><img alt=""></dialog><script src="{root}app.js"></script></body></html>'''
def card(i,root):
    s=Path(i['file']).stem;f=e(i['file']);t=e(i['title'])
    return f'''<figure style="--c:{i['color']}"><img class="zoom" src="{root}{f}" alt="{t}" loading="lazy">
<figcaption><h2>{t}</h2><small dir="ltr">{f}</small><a class="dl" href="{root}{f}" download="{f}">تنزيل الأصلية</a>
<a href="{root}{s}.html">رابط الصورة</a></figcaption></figure>'''
Path('index.html').write_text(page(D['name'],'','og.jpg',
 '<div class="intro"><h1>صور موديل 307، مقاسات 14 و16 و18</h1><p>اضغط على الصورة تشوفها كاملة، أو دوس «تنزيل الأصلية» تحتها.</p></div><main>'+''.join(card(i,'') for i in D['items'])+'</main>',''),'utf-8')
for i in D['items']:
    s=Path(i['file']).stem
    Path(f'{s}.html').write_text(page(f"{i['title']} | {D['name']}",f'{s}.html',i['file'],
     '<main class="one">'+card(i,'')+'</main>',''),'utf-8')
print('تم بناء',len(D['items']),'صور')
