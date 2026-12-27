import json,html
from lessons import V
CSS='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#fff;color:#111;font:500 46px/1.42 Inter;overflow:hidden;position:relative}
header{position:absolute;inset:0 0 auto 0;height:350px;background:var(--c);color:#fff;padding:64px 64px 0}
header small{display:block;font:600 34px/1.3 Inter;opacity:.92;margin-bottom:22px}header h1{font:800 76px/1.08 "Inter Display",Inter;letter-spacing:-1.5px;max-width:940px}header.t h1{max-width:760px}
main{position:absolute;top:350px;left:0;right:0;height:1210px;padding:56px 64px;display:flex;flex-direction:column;gap:40px;justify-content:center}
.big{font:700 66px/1.22 "Inter Display",Inter;letter-spacing:-.8px}.ans{color:var(--c);font-size:88px}.bad{color:#777}
.ps{font-size:52px;line-height:1.5}mark{background:none;color:inherit;border-radius:8px;padding:2px 4px;margin:0 -4px;box-decoration-break:clone;-webkit-box-decoration-break:clone}mark.on{background:#ffd84a}
.ops{display:flex;flex-direction:column;gap:18px}.op{display:flex;gap:24px;border:4px solid #d5d8de;border-radius:22px;padding:17px 26px;font-size:42px;line-height:1.26}.op>b{font-weight:800;min-width:44px;color:var(--c)}.op i{display:block;font:700 36px/1.25 Inter;margin-top:4px;color:var(--c)}
.op.x{background:#f1f2f4;border-color:#f1f2f4;color:#8a9099}.op.x>b{color:#8a9099}.op.x>div{text-decoration:none}.op.x i{color:#b3261e}.op.k{border-color:#127a43;background:#e4f5ea}.op.k i,.op.k>b{color:#127a43}
.li{display:flex;flex-direction:column;gap:34px}.li>div{border-left:0;display:block}.li b{display:block;font:800 68px/1.15 "Inter Display",Inter;color:var(--c);letter-spacing:-1px}.li span{font-size:48px;line-height:1.35}.li.r span{font-weight:600}.li.r{gap:18px}
.chips{display:flex;flex-wrap:wrap;gap:26px}.chips b{font:800 62px/1 Inter;padding:34px 44px;border-radius:24px;border:5px solid #c9cdd4}.chips .k{background:#127a43;border-color:#127a43;color:#fff}.chips .x{color:#a3a8b0;background:#f1f2f4;border-color:#f1f2f4;text-decoration:line-through}
.cd{display:none}.cd.on{display:flex;position:fixed;top:120px;right:64px;width:168px;height:168px;border-radius:50%;background:#ffd84a;color:#111;font:800 88px/1 "Inter Display",Inter;align-items:center;justify-content:center}
footer{position:absolute;left:0;right:0;bottom:0;height:360px;background:#14161a;color:#fff;padding:44px 64px 0;font:500 44px/1.38 Inter}
.g{color:#8a9099;font-weight:600}
.q2{display:grid;grid-template-columns:1fr 1fr;gap:20px}.q2 i{font:700 38px/1.2 Inter;color:#5b6068;text-align:center}.q2>div{border:4px solid #d5d8de;border-radius:22px;padding:28px;min-height:330px}.q2 b{display:block;font:800 48px/1.12 "Inter Display",Inter;color:var(--c);margin-bottom:14px}.q2 span{display:block;font-size:40px;line-height:1.3}
.lad{display:flex;flex-direction:column;gap:18px}.lad>div{background:var(--c);color:#fff;border-radius:20px;padding:26px 34px}.lad>div+div{background:color-mix(in srgb,var(--c) 88%,#fff)}.lad b{display:block;font:800 50px/1.12 "Inter Display",Inter}.lad span{font-size:38px;line-height:1.3}
.ch{display:flex;flex-direction:column;gap:64px}.ch>div{border:4px solid #d5d8de;border-radius:20px;padding:28px 32px;font-weight:700;font-size:48px;line-height:1.2;position:relative}.ch>div+div::before{content:"why?";position:absolute;top:-60px;left:34px;font:700 36px/1.4 Inter;color:var(--c)}
.li:has(>div:nth-child(5)){gap:22px}.li:has(>div:nth-child(5)) b{font-size:58px}.li:has(>div:nth-child(5)) span{font-size:44px}
.bar{position:absolute;left:0;bottom:0;height:14px;background:#ffd84a}.hid{visibility:hidden}'''
json.dump([dict(id=v['id'],c=v['c'],head=v['tag'],name=v['name'],scenes=[dict(t=s[0],h=s[1],b=s[2]) for s in v['scenes']]) for v in V],open('deck.json','w'))
open('css.css','w').write(CSS)
