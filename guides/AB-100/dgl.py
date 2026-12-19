"""Generate the ORIGINAL inline-SVG diagram library for the public AB-100 guide.

Clean-room: these are original schematic diagrams in our own visual style, expressing
well-documented, factual Azure AI Foundry concepts (project topology, model selection,
RAG, agents, deployment options, content safety, evaluation, security, vision, speech,
search/retrieval, document extraction). No Microsoft images/slides are used or reproduced.
Each diagram is saved to assets/diagrams/<id>.svg with a responsive viewBox.
"""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "diagrams")
os.makedirs(OUT, exist_ok=True)

# palette
NAVY="#0b3d63"; BLUE="#0f6cbd"; BLUEL="#3a9bdc"; PALE="#eaf3fb"; INK="#1b2733"
MUTE="#5b6b7a"; OK="#107c41"; WARN="#b45309"; DANGER="#b3261e"; PURP="#5c2d91"
LINE="#c9d6e2"; WHITE="#ffffff"; PALE2="#dcebf8"
FONT="font-family='Segoe UI,Arial,sans-serif'"

def esc(s): return html.escape(str(s), quote=True)

def svg(w, h, body, title=""):
    t = f"<title>{esc(title)}</title>" if title else ""
    return (f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' "
            f"role='img' aria-label='{esc(title)}' {FONT}>{t}"
            f"<rect x='0' y='0' width='{w}' height='{h}' fill='{WHITE}'/>{body}</svg>")

def box(x,y,w,h,fill=BLUE,txt_="",sub="",tc=WHITE,r=10,fs=17,sfs=12.5,stroke="none",tcsub=None):
    o=f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
    if txt_ and sub:
        o+=f"<text x='{x+w/2}' y='{y+h/2-4}' text-anchor='middle' fill='{tc}' font-size='{fs}' font-weight='600'>{esc(txt_)}</text>"
        o+=f"<text x='{x+w/2}' y='{y+h/2+15}' text-anchor='middle' fill='{tcsub or tc}' font-size='{sfs}'>{esc(sub)}</text>"
    elif txt_:
        o+=f"<text x='{x+w/2}' y='{y+h/2+6}' text-anchor='middle' fill='{tc}' font-size='{fs}' font-weight='600'>{esc(txt_)}</text>"
    return o

def txt(x,y,s,fill=INK,fs=13,w="400",anchor="start",italic=False):
    st=" font-style='italic'" if italic else ""
    return f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{fill}' font-size='{fs}' font-weight='{w}'{st}>{esc(s)}</text>"

def defs_arrow():
    return (f"<defs><marker id='ah' markerWidth='10' markerHeight='10' refX='8' refY='3' orient='auto' markerUnits='strokeWidth'>"
            f"<path d='M0,0 L8,3 L0,6 Z' fill='{MUTE}'/></marker>"
            f"<marker id='ahb' markerWidth='10' markerHeight='10' refX='8' refY='3' orient='auto' markerUnits='strokeWidth'>"
            f"<path d='M0,0 L8,3 L0,6 Z' fill='{BLUE}'/></marker>"
            f"<marker id='ahg' markerWidth='10' markerHeight='10' refX='8' refY='3' orient='auto' markerUnits='strokeWidth'>"
            f"<path d='M0,0 L8,3 L0,6 Z' fill='{OK}'/></marker></defs>")

def arrow(x1,y1,x2,y2,color=MUTE,dash=False,w=2):
    d=" stroke-dasharray='6 5'" if dash else ""
    mk="ah"
    if color==BLUE: mk="ahb"
    elif color==OK: mk="ahg"
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{w}'{d} marker-end='url(#{mk})'/>"

def chip(x,y,w,h,s,fill=PALE,tc=NAVY,fs=12.5,r=6,stroke=LINE):
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='1'/>"
            + txt(x+w/2,y+h/2+4,s,fill=tc,fs=fs,w="600",anchor="middle"))

D={}
