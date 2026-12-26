"""Chinese name under the English wordmark, as outlines so it looks the same on every phone."""
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FT='/usr/share/fonts/opentype/noto/NotoSerifCJK-SemiBold.ttc'
C=TTCollection(FT);F=[f for f in C.fonts if 'SC' in str(f['name'].getDebugName(4))][0]
G=F.getGlyphSet();M=F.getBestCmap();U=F['head'].unitsPerEm
def line(txt,x0,x1,base,size):
    k=size/U;n=len(txt);step=(x1-x0-size)/(n-1);p=SVGPathPen(G,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.'))
    for i,ch in enumerate(txt): G[M[ord(ch)]].draw(TransformPen(p,(k,0,0,-k,x0+i*step,base)))
    return p.getCommands()
W=214
# same layout as the printed brochure: English on one line, Chinese centred underneath
FAM="font-family=\"'Cormorant Garamond', Georgia, serif\" font-weight=\"600\" font-size=\"18.5\" lengthAdjust=\"spacingAndGlyphs\""
INNER=(f'<text x="0" y="15" {FAM} textLength="92" fill="#2a2325" style="font-variant-ligatures: none; font-feature-settings: \'liga\' 0, \'clig\' 0, \'calt\' 0">MACQUARIE</text><text x="97.5" y="15" {FAM} textLength="116.5" fill="#6e6265">CHIROPRACTIC</text>'
 f'<path fill="#2a2325" d="{line("迈钶瑞",4,68.5,41.5,20.5)}"/><path fill="#6e6265" d="{line("脊椎矫正诊所",78,210,41.5,20.5)}"/>')
def logo(svg):
    """any wordmark svg -> English on top, Chinese name underneath"""
    assert svg.startswith('<svg role="img" aria-label="Macquarie Chiropractic') and svg.endswith('</svg>')
    return f'<svg role="img" aria-label="Macquarie Chiropractic 迈钶瑞脊椎矫正诊所" viewBox="0 0 {W} 48" style="width: {W}px; height: 48px; overflow: visible">{INNER}</svg>'
if __name__=='__main__':
    # swap the logo in every page file: python3 tools/home/zhlogo.py
    import re,glob,os,json
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
    new=json.dumps(logo('<svg role="img" aria-label="Macquarie Chiropractic"></svg>'),ensure_ascii=False)[1:-1]
    for f in ['mcsite.js']+sorted(glob.glob('m/*.json')):
        t=open(f,encoding='utf-8',newline='').read()
        t,n=re.subn(r'<svg role=\\"img\\" aria-label=\\"Macquarie Chiropractic.*?</svg>',lambda m:new,t)
        open(f,'w',encoding='utf-8',newline='').write(t);print(f,n)
