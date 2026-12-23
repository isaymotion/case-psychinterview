#!/usr/bin/env python3
"""Canva decks (SlidesCarnival) -> slide templates for PsychInterview.

A deck exported from Canva has its artwork on the slides and blank layouts, so make_template.py leaves nothing. This script
takes chosen slides, keeps only the artwork named in SPEC (no text, photos, tables or people), renders each as a picture,
adds a plain panel for the case text, and writes a 13.33 x 7.5 in template with ten layouts:
Title Slide, Section 1-4, Content 1-4, Closing. Each layout has one picture as its background.

    python3 canva_template.py <folder with the original decks> <app folder> [name ...]

Needs LibreOffice, pdftoppm, python-pptx, lxml, Pillow. The original decks are not in the repo (SlidesCarnival's licence, CC BY 4.0,
allows adapted versions with credit but not passing on the files as they are); the credit is in each file's properties,
in TEMPLATES (slides.js) and in What's new.
Coordinates in SPEC are pixels of a 660 x 371 slide. keep = positions of the elements on the slide, back to front."""
import sys, os, re, io, zipfile, subprocess, tempfile, copy, shutil
from lxml import etree
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_template
A='http://schemas.openxmlformats.org/drawingml/2006/main'; P='http://schemas.openxmlformats.org/presentationml/2006/main'; R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
N={'a':A,'p':P,'r':R}; K=13.3333/660
PANEL=(30,86,630,344); TB=(48,18,612,76)        # the text panel and the title above it, on content slides
def L(slide, keep, title, color='dk2', move=None, sub=None, align='ctr', panel=None, anchor='ctr'):
    return dict(slide=slide, keep=keep, move=move or {}, title=title, color=color, sub=sub, align=align, panel=panel, anchor=anchor)
def C(slide, keep, title=TB, color='dk2', move=None, align='ctr'): return L(slide, keep, title, color, move, None, align, PANEL)
SPEC={
 'machines': dict(fonts=('Arial','Arial'), panel=('#FFF9EA','#000000',4), dk='151515',
   colors=dict(dk2='151515', lt2='FFF9EA', accent1='C2501F', accent2='2F53D6', accent3='3F7F22', accent4='9A6B00', accent5='1C7FA0', accent6='B3261E'),
   layouts=[L(1,[0,2,3,4,5,6,7],(130,205,640,300), sub=(130,305,640,335)),
     L(20,[0],(100,130,560,230),sub=(100,235,560,265)), L(22,[1,2,3,6],(30,120,350,240),sub=(30,245,350,275),align='l'),
     L(18,[0,1,2],(35,90,405,200),sub=(35,205,405,235),align='l'), L(4,[1,5,6,7],(110,120,550,220),'lt1',sub=(110,225,550,255)),
     C(9,[5,6],(140,14,560,80),move={5:(8,8,.62)}), C(22,[1,2,3,6],(100,14,500,80),move={1:(545,-20,.75),3:(6,8,.85),2:(-300,0,1),6:(-300,0,1)}),
     C(13,[0,1],(205,14,640,80)), C(4,[6,7],color='lt1'),
     L(15,[0,1,3,4,5,6],(130,130,490,215),sub=(170,220,520,250))]),
 'floral': dict(fonts=('Georgia','Calibri'), panel=('#FFF6EC',None,0), dk='20264A',
   colors=dict(dk2='20264A', lt2='FFF6EC', accent1='2C6E73', accent2='0B5A78', accent3='B0337F', accent4='4A7A42', accent5='6B5FC7', accent6='A8461F'),
   layouts=[L(1,[0],(60,8,600,72),move={0:(0,158,1)}, sub=(60,74,600,98)),
     L(4,[0],(250,120,640,225),sub=(250,230,640,260)), L(8,[1],(25,120,420,225),'lt2',sub=(25,230,420,260)), L(17,[1],(250,120,640,225),sub=(250,230,640,260)),
     L(6,[0,1],(20,40,500,115),sub=(20,115,500,140),align='l'),
     C(6,[1],(36,14,515,80),align='l'), C(8,[1],(36,14,425,80),'lt2',align='l'), C(17,[1],(245,14,626,80),align='l'), C(12,[1],(270,14,626,80),'lt2',align='l'),
     L(26,[0],(135,165,525,225),sub=(150,226,510,252))]),
 'magnets': dict(fonts=('Arial Black','Arial'), panel=('#FFFFFF',None,0), dk='1C1C1C',
   colors=dict(dk2='C5350F', lt2='EDEBE7', accent1='C5350F', accent2='12709C', accent3='3E7F26', accent4='8F6A00', accent5='2F8FB5', accent6='5B4A9E'),
   layouts=[L(1,[0,1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19],(40,238,590,305),sub=(90,304,540,330)),
     L(5,[0,1],(415,235,650,330),sub=(415,332,650,358),align='r'), L(19,[0,1,6,7],(285,120,645,225),sub=(285,230,645,260),align='l'),
     L(18,[0,11,12,13,14],(60,140,600,235),sub=(60,238,600,266)), L(15,[0,1,6,7],(70,25,590,125),sub=(70,232,590,262),move={0:(0,140,1),1:(0,140,1)}),
     C(8,[0,1,2,3,5,6,7],(105,14,540,80)), C(9,[6,7,8,9],(70,14,545,80)), C(11,[0,7],(90,14,570,80)), C(15,[6,7],(75,14,585,80)),
     L(13,[0,1,2,3,4,5,6,7,8,9],(110,130,550,215),sub=(140,216,520,242))]),
 'transformation': dict(fonts=('Trebuchet MS','Trebuchet MS'), panel=('#FFFFFF','#0B3FA8',3), dk='14233F',
   colors=dict(dk2='0B3FA8', lt2='EAF6FF', accent1='0B3FA8', accent2='B23A8C', accent3='3C7D0E', accent4='946200', accent5='0E7FA6', accent6='C23B34'),
   layouts=[L(1,[0,1,3],(60,22,600,128),sub=(130,130,610,156)),
     L(11,[0,3,4,5,6],(320,120,640,225),sub=(320,228,640,258)), L(14,[0,3,4,5,6],(20,110,325,220),sub=(20,224,325,254)),
     L(5,[0],(50,60,610,150),sub=(50,155,610,185)), L(20,[3,7,8,9],(50,60,610,150),sub=(50,155,610,185)),
     C(11,[3,5],(120,14,540,80),move={3:(560,12,1),5:(0,30,1)}), C(9,[60],(60,14,560,80)), C(1,[1,3],(150,14,560,80),move={1:(-20,-30,.62),3:(575,12,1)}), C(3,[3],(60,14,560,80),move={3:(572,2,.8)}),
     L(8,[0,4,5],(60,60,600,145),sub=(60,150,600,180))]),
 'electricity': dict(fonts=('Arial','Arial'), panel=('#FFF8EA','#464664',3), dk='2E2E4A',
   colors=dict(dk2='2E2E4A', lt2='FFF8EA', accent1='C73E30', accent2='1557C0', accent3='2F7F86', accent4='9A6200', accent5='5B5AA8', accent6='A32D4B'),
   layouts=[L(1,[0,1,2,3],(90,150,570,224),sub=(110,24,550,52)),
     L(8,[0,2,3,4,5],(135,125,505,235),sub=(150,238,490,266)), L(2,[0,7],(60,150,600,245),sub=(60,250,600,280)),
     L(21,[0,1,2],(40,60,425,170),sub=(40,172,425,200),align='l'), L(20,[0,3,4],(180,130,585,235),sub=(180,238,585,266)),
     C(3,[0,11,12],(98,18,540,80)), C(11,[0,1],(150,18,620,80),align='l'), C(4,[0,11,12],(130,18,530,80)), C(12,[0,6],(40,18,535,80),align='l'),
     L(15,[0,2,3],(40,60,460,150),'lt2',sub=(40,152,460,180),align='l')]),
}
def els(root): return [e for e in root.find('.//p:spTree',N) if etree.QName(e).localname in ('sp','pic','grpSp','graphicFrame','cxnSp')]
def xfrm(e):
    q=etree.QName(e).localname; return e.find('p:grpSpPr/a:xfrm' if q=='grpSp' else 'p:spPr/a:xfrm',N)
def render(deck, specs, tmp):
    """one picture (2000 x 1125) per spec, in order"""
    out=[None]*len(specs); left=list(range(len(specs)))
    while left:   # a slide used twice needs two passes
        now={}; 
        for i in list(left):
            if specs[i]['slide'] not in now: now[specs[i]['slide']]=i; left.remove(i)
        z=zipfile.ZipFile(deck); f=os.path.join(tmp,'d.pptx'); o=zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED)
        pres=z.read('ppt/presentation.xml').decode(); rel=z.read('ppt/_rels/presentation.xml.rels').decode()
        ids={m[1]:m[0] for m in [(re.search(r'\bId="([^"]+)"',r).group(1), re.search(r'Target="[^"]*slides/slide(\d+)\.xml"',r).group(1)) for r in re.findall(r'<Relationship\b[^>]*slides/slide\d+\.xml"[^>]*>',rel)]}
        order=sorted(now); lst=''.join(re.search(r'<p:sldId\b[^>]*r:id="%s"[^>]*/>'%ids[str(n)],pres).group(0) for n in order)
        pres=re.sub(r'(<p:sldIdLst>).*?(</p:sldIdLst>)',lambda m:m.group(1)+lst+m.group(2),pres,flags=re.S)
        for n in z.namelist():
            b=z.read(n); m=re.match(r'ppt/slides/slide(\d+)\.xml$',n)
            if n=='ppt/presentation.xml': b=pres.encode()
            elif m and int(m.group(1)) in now:
                s=specs[now[int(m.group(1))]]; root=etree.fromstring(b); E=els(root)
                for i,e in enumerate(E):
                    if i not in s['keep']: e.getparent().remove(e); continue
                    for t in e.iter('{%s}t'%A): t.text=''
                    if i in s['move']:
                        x,y,k=s['move'][i]; q=xfrm(e); off,ext=q.find('a:off',N),q.find('a:ext',N); u=18288000/660
                        off.set('x',str(int(x*u))); off.set('y',str(int(y*u))); ext.set('cx',str(int(int(ext.get('cx'))*k))); ext.set('cy',str(int(int(ext.get('cy'))*k)))
                b=etree.tostring(root)
            o.writestr(n,b)
        o.close(); subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',tmp,f],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for g in os.listdir(tmp):
            if g.startswith('q-'): os.remove(os.path.join(tmp,g))
        subprocess.run(['pdftoppm','-png','-scale-to-x','2000','-scale-to-y','1125',os.path.join(tmp,'d.pdf'),os.path.join(tmp,'q')],check=True)
        pg=sorted(g for g in os.listdir(tmp) if g.startswith('q-')); assert len(pg)==len(order)
        for n,g in zip(order,pg): out[now[n]]=Image.open(os.path.join(tmp,g)).convert('RGB').copy()
    return out
def ph(i, kind, box, size, color, align, anchor, font, bold, idx=''):
    x,y,x2,y2=[int(v*K*914400) for v in box]
    return f'''<p:sp xmlns:p="{P}" xmlns:a="{A}"><p:nvSpPr><p:cNvPr id="{i}" name="{kind} {i}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="{kind}"{idx}/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{x2-x}" cy="{y2-y}"/></a:xfrm></p:spPr><p:txBody><a:bodyPr lIns="45720" tIns="0" rIns="45720" bIns="0" anchor="{anchor}"><a:normAutofit/></a:bodyPr><a:lstStyle><a:lvl1pPr marL="0" indent="0" algn="{align}"><a:lnSpc><a:spcPct val="95000"/></a:lnSpc><a:spcBef><a:spcPts val="0"/></a:spcBef><a:buNone/><a:defRPr sz="{size}" b="{bold}"><a:solidFill><a:schemeClr val="{color}"/></a:solidFill><a:latin typeface="{font}"/></a:defRPr></a:lvl1pPr></a:lstStyle><a:p><a:r><a:rPr lang="en-US"/><a:t>{'‹#›' if kind=='sldNum' else 'Text'}</a:t></a:r></a:p></p:txBody></p:sp>'''
def build(name, src, app):
    S=SPEC[name]; tmp=tempfile.mkdtemp(); im=render(os.path.join(src,name+'.pptx'), S['layouts'], tmp)
    prs=Presentation(); prs.slide_width,prs.slide_height=12192000,6858000
    sl=prs.slides.add_slide(prs.slide_layouts[0]); sl.notes_slide.notes_text_frame.text='x'      # makes the notes master the app needs for speaker notes
    prs.slide_layouts.remove(prs.slide_layouts[10])
    m=prs.slide_master
    for s in m.placeholders:
        s.left,s.width=int(s.left*4/3),int(s.width*4/3)
    names=['Title Slide']+[f'Section {i}' for i in (1,2,3,4)]+[f'Content {i}' for i in (1,2,3,4)]+['Closing']; types=['title']+['secHead']*4+['titleOnly']*4+['cust']
    out=os.path.join(app,'templates',name+'-bg'); shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
    for lay,s,pic,nm,ty in zip(list(prs.slide_layouts),S['layouts'],im,names,types):
        if s['panel']:
            fill,line,w=S['panel']; big=Image.new('L',(4000,2250),0); f=4000/660; b=[v*f for v in s['panel']]; r=40
            if line:
                ImageDraw.Draw(big).rounded_rectangle([b[0]-w*2,b[1]-w*2,b[2]+w*2,b[3]+w*2],r+w*2,fill=255); pic.paste(Image.new('RGB',pic.size,line),(0,0),big.resize(pic.size,Image.LANCZOS)); big.paste(0,(0,0,4000,2250))
            ImageDraw.Draw(big).rounded_rectangle(b,r,fill=255); pic.paste(Image.new('RGB',pic.size,fill),(0,0),big.resize(pic.size,Image.LANCZOS))
        if nm=='Closing':   # the credit the licence asks for, on the last slide of every deck
            ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22); tx='Slide design adapted from SlidesCarnival (slidescarnival.com), CC BY 4.0'; g=ImageDraw.Draw(pic); w=g.textlength(tx,font=ft); X=(2000-w)/2
            g.rounded_rectangle([X-16,1076,X+w+16,1112],10,fill='#FFFFFF'); g.text((X,1081),tx,font=ft,fill='#333333')
        num=os.path.basename(str(lay.part.partname)).replace('.xml',''); jp=os.path.join(out,num+'.jpg'); pic.resize((1600,900),Image.LANCZOS).save(jp,quality=80,optimize=True,progressive=True)
        _,rid=lay.part.get_or_add_image_part(jp)
        e=lay._element; e.set('type',ty); e.set('preserve','1'); c=e.find('p:cSld',N); c.set('name',nm); bg=c.find('p:bg',N)
        if bg is not None: c.remove(bg)
        c.insert(0,etree.fromstring(f'<p:bg xmlns:p="{P}" xmlns:a="{A}" xmlns:r="{R}"><p:bgPr><a:blipFill dpi="0" rotWithShape="1"><a:blip r:embed="{rid}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:effectLst/></p:bgPr></p:bg>'))
        t=c.find('p:spTree',N)
        for x in els(e): t.remove(x)
        kind='ctrTitle' if ty=='title' else 'title'; an='b' if s['sub'] and ty!='title' else 'ctr'
        t.append(etree.fromstring(ph(2,kind,s['title'],{'title':5400,'titleOnly':3200}.get(ty,4800),s['color'],s['align'],an,'+mj-lt',1)))
        if s['sub']: t.append(etree.fromstring(ph(3,'subTitle' if ty=='title' else 'body',s['sub'],2000,'tx1' if s['color'] not in('lt1','lt2') else s['color'],s['align'],'ctr','+mn-lt',1,' idx="1"')))
        if ty=='titleOnly': t.append(etree.fromstring(ph(4,'sldNum',(575,328,622,342),1100,'tx1','r','ctr','+mn-lt',0,' sz="quarter" idx="12"')))
    prs.core_properties.title=name.capitalize(); prs.core_properties.author='Adapted from a SlidesCarnival template'; prs.core_properties.comments='Adapted from a free template by SlidesCarnival (https://www.slidescarnival.com), CC BY 4.0. Text, photos and most elements removed; layouts, panels and colors changed.'
    f=os.path.join(tmp,'o.pptx'); prs.save(f)
    z=zipfile.ZipFile(f); g=os.path.join(tmp,'t.pptx'); o=zipfile.ZipFile(g,'w')
    for n in z.namelist():
        b=z.read(n)
        if re.match(r'ppt/theme/theme\d+\.xml',n):
            x=b.decode()
            for k,v in dict(S['colors'],dk1=S['dk'],lt1='FFFFFF').items(): x=re.sub(r'<a:%s>.*?</a:%s>'%(k,k),f'<a:{k}><a:srgbClr val="{v}"/></a:{k}>',x,flags=re.S)
            for k,v in zip(('major','minor'),S['fonts']): x=re.sub(r'(<a:%sFont>\s*<a:latin typeface=")[^"]*'%k,lambda q:q.group(1)+v,x)
            b=x.encode()
        o.writestr(n,b)
    o.close(); dst=os.path.join(app,'templates',name+'.pptx'); make_template.main(g,dst)
    x=zipfile.ZipFile(dst); print(name, os.path.getsize(dst)//1024,'KB; pictures',sum(os.path.getsize(os.path.join(out,q)) for q in os.listdir(out))//1024,'KB'); shutil.rmtree(tmp)
if __name__=='__main__':
    for n in sys.argv[3:] or SPEC: build(n, sys.argv[1], sys.argv[2])
