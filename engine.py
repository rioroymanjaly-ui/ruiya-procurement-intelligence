from decimal import Decimal as D
from datetime import date

def money(x): return D(str(x)).quantize(D('.01'))
def evaluate(r,q):
    qty=int(r['qty']); price=D(str(q['unit'])); freight=D(str(q['freight'])); duty=D(str(q['duty'])); other=D(str(q['other']))
    if qty<=0 or min(price,freight,duty,other)<0 or duty>100: raise ValueError('Invalid commercial inputs')
    goods=qty*price; customs=money((goods+freight)*duty/100); cost=money(goods+freight+customs+other); revenue=money(qty*D(str(r['sale'])))
    blockers=[]
    for k in ('part','condition'):
        if r[k].strip().casefold()!=q[k].strip().casefold(): blockers.append(k+' mismatch')
    if qty<int(q['moq']): blockers.append('MOQ')
    if int(q['stock'])<qty: blockers.append('stock')
    if int(q['days'])>int(r['max_days']): blockers.append('lead time')
    if not r['confirmed']: blockers.append('buyer not confirmed')
    if revenue<300: blockers.append('revenue below EUR 300')
    if not q['verified'] or not q['source']: blockers.append('supplier evidence missing')
    if not q['compliance']: blockers.append('compliance not reviewed')
    if q['expiry']<date.today().isoformat(): blockers.append('quote expired')
    if revenue<=cost: blockers.append('nonpositive contribution')
    if r['demo'] or q['demo']: blockers.append('simulation only')
    return dict(supplier=q['supplier'],landed=float(cost),duty=float(customs),revenue=float(revenue),contribution=float(revenue-cost),margin=float((revenue-cost)/revenue*100) if revenue else 0,days=q['days'],quality=q['quality'],delivery=q['delivery'],score=round((q['quality']+q['delivery'])/2,1) if q['quality'] is not None and q['delivery'] is not None else None,status='REVIEW REQUIRED' if not blockers else 'BLOCKED',blockers='; '.join(blockers),source=q['source'])
