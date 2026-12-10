import json, datetime, re
from specs import D
from compat import C, F
S={d[0]:d for d in D}
CTA="📩 Nhắn tin để được tư vấn chi tiết và đúng size bồn cầu nhà bạn!"
TAG="#krasen #napboncau #naproiem #suachuanhacua"
def info(code):
    c,t1,t2,size,adj,s2,bh=S[code]; return t1,t2,size,adj,s2,bh
def cap(code,v):
    t1,t2,size,adj,(w,wd),bh=info(code); comp=C[code]; feat=F.get(code)
    bx=code=='BX10X20CM'
    if bx:
        L=[[f"🔧 BỘ XẢ CAO CẤP {code} – CHO BỒN CẦU LIỀN KHỐI",
            "", "▪ Đường kính ống xả 10cm, cao 20cm","▪ Nhựa ABS cao cấp phủ bóng","▪ Bảo hành 3 năm","▪ Sản xuất tại Việt Nam",
            "", f"✅ Phù hợp: {comp}."],
           [f"Bồn cầu liền khối xả yếu, rò nước? Thay ngay bộ xả {code} của Krassen.",
            "", f"Bộ xả có đường kính ống xả 10cm, cao 20cm, làm từ nhựa ABS cao cấp phủ bóng, sản xuất tại Việt Nam và được bảo hành 3 năm.",
            "", f"Dùng cho {comp}."],
           [f"❓ Bộ xả {code} lắp cho bồn nào?", f"→ {comp[0].upper()+comp[1:]}.",
            "❓ Chất liệu?", "→ Nhựa ABS cao cấp phủ bóng, sản xuất tại Việt Nam.",
            "❓ Bảo hành?", "→ 3 năm."]]
        return "\n".join(L[v]+["",CTA,"",TAG])
    drop = "rơi nhanh" if code=='KS05TB' else "rơi chậm, đóng êm không gây tiếng ồn"
    bhline = f"Bảo hành {bh}" if bh else "Nhựa PP nguyên sinh không ố màu"
    if v==0:
        L=[f"✨ NẮP BỒN CẦU {t1.upper()} {t2.upper()} – MÃ {code}","",
           f"▪ Kích thước {size}, {adj} (tính từ mũi nắp đến tâm 2 chân vít)",
           f"▪ {w} – {wd}", f"▪ {drop[0].upper()+drop[1:]}", "▪ Màu trắng sữa phủ bóng, hạn chế trầy xước",
           f"▪ {bhline}"]
        if feat: L.append(f"▪ {feat}")
        L+=["",f"✅ Thay thế cho: {comp}."]
    elif v==1:
        first=comp.split(';')[0].split(',')[0]
        opener=(f"Nhà bạn đang dùng bồn cầu {first} hay dòng tương tự? Nắp {code} của Krassen là lựa chọn vừa vặn." if first[0].isupper() and ' và ' not in first and len(first)<25
                else f"Đang tìm nắp thay cho bồn cầu nhà mình? Tham khảo nắp {code} của Krassen.")
        L=[opener,"",
           f"Nắp kiểu {(t1[4:] if t1.startswith('Nắp ') else t1)[0].lower()+(t1[4:] if t1.startswith('Nắp ') else t1)[1:]}, {t2}, kích thước {size}, {adj}. {feat+'. ' if feat else ''}"
           f"Chất liệu nhựa PP nguyên sinh, trắng sữa phủ bóng, {drop}." + (f" Bảo hành {bh}." if bh else ""),
           "", f"Dòng bồn phù hợp: {comp}."]
    else:
        L=[f"❓ Nắp {code} kích thước bao nhiêu?", f"→ {size}, {adj}.",
           "❓ Lắp được bồn nào?", f"→ {comp}.",
           "❓ Có êm không?", f"→ {drop[0].upper()+drop[1:]}." if code!='KS05TB' else "→ Đây là dòng nắp thường rơi nhanh, nhựa PP nguyên sinh bền chắc.",
           "❓ Bảo hành thế nào?" if bh else "❓ Chất liệu?", f"→ {bh}." if bh else f"→ {w}, {wd}."]
    return "\n".join(L+["",CTA,"",TAG])
ORDER=["KS41U","KS500LK","KS12U","KS609TC","KS08TB","KS15U","KS808","KS42TC","KS07LH","KS23U","KS07B","KS11HA",
"KS09TB","KS600VS","KS17TS","KS602K","KS12VB","KS09U","KS504CR","KS07U","KSV43","KS500RK","KS22VT","BX10X20CM",
"KS21MINI","KS23VT","KS005T","KSV42T","KS45HA","KS608U","KS09HA","KS07TB","KS05TB"]
assert sorted(ORDER)==sorted(S)
PAGES=[("Krassen Hà Nội","1022190797633949"),("Krassen Nắp bồn cầu chính hãng","760540450484887"),
("Krassen - Đẳng Cấp Phòng Tắm","739402342581068"),("Krassen Hải Phòng","688853764307675"),("Krassen - TBVS cao cấp","108311425017369")]
start=datetime.date(2026,12,11); rows=[]
TH=['Thứ 2','Thứ 3','Thứ 4','Thứ 5','Thứ 6','Thứ 7','CN']
for r in range(15):
    day=start+datetime.timedelta(days=2*r)
    for p,(pn,pid) in enumerate(PAGES):
        k=5*r+p; code=ORDER[k%33]; n=k//33
        img=f"{code}_{'ab'[n%2]}.jpg"
        rows.append(dict(round=r+1,date=day.isoformat(),dow=TH[day.weekday()],page=pn,page_id=pid,code=code,image=img,cap_no=n+1,caption=cap(code,n)))
json.dump(rows,open('schedule.json','w'),ensure_ascii=False,indent=1)
# kiem tra
from collections import Counter
for r in range(15):
    cs=[x['code'] for x in rows[5*r:5*r+5]]; assert len(set(cs))==5
for pid in set(x['page_id'] for x in rows):
    cs=[x['code'] for x in rows if x['page_id']==pid]; assert len(cs)==len(set(cs)),pid
caps=[x['caption'] for x in rows]; assert len(caps)==len(set(caps))
for x in rows:
    c=x['caption']; assert x['code'] in c and CTA in c and TAG in c and 'đ' not in re.findall(r'\d+\s*đ',c)
    bh=S[x['code']][6]
    if bh and x['cap_no']!=0: pass
print(len(rows), rows[-1]['date'], Counter(x['code'] for x in rows).most_common(3))
