"""Chinese name beside the wordmark, as outlines so it looks the same on every phone."""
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
X0,X1=139,214
ZH=f'<path d="M128 3v41" stroke="#d9cfd1" stroke-width="1.5" fill="none"/><path fill="#2a2325" d="{line("麦钶瑞",X0,X1,20.5,23)}"/><path fill="#6e6265" d="{line("脊椎矫正",X0,X1,43,18)}"/>'
def logo(svg):
    """old wordmark svg -> wordmark with the Chinese name"""
    s=svg.replace('aria-label="Macquarie Chiropractic"','aria-label="Macquarie Chiropractic 麦钶瑞脊椎矫正"')
    s=s.replace('viewBox="0 0 118 48" style="width: 118px; height: 48px; overflow: visible"',f'viewBox="0 0 {X1} 48" style="width: {X1}px; height: 48px; overflow: visible"')
    assert s!=svg;return s.replace('</svg>',ZH+'</svg>')
if __name__=='__main__': print(len(ZH))
