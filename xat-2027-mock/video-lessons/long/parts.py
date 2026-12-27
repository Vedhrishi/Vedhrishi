def O(rows):
    h='<div class="ops">'
    for l,t,x,why in rows:
        a=f'data-k="{-x}"' if x<0 else f'data-x="{x}"'
        h+=f'<div class="op" {a}><b>{l}</b><div>{t}<i data-b="{abs(x)}">{why}</i></div></div>'
    return h+'</div>'
def LI(rows,s=0): return '<div class="li">'+''.join(f'<div data-b="{s+i}"><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(rows))+'</div>'
def Q2(top,cells): return f'<div class="q2"><i>{top[0]}</i><i>{top[1]}</i>'+''.join(f'<div data-b="{n}"><b>{a}</b><span>{b}</span></div>' for a,b,n in cells)+'</div>'
def LAD(rows,s): return '<div class="lad">'+''.join(f'<div data-b="{s+i}" style="width:{100-i*7}%;opacity:1"><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(rows))+'</div>'
def CH(rows): return '<div class="ch">'+''.join(f'<div data-b="{n}">{t}</div>' for t,n in rows)+'</div>'
CD='<div class="cd"></div>'
