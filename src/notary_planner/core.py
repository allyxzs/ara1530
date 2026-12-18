"""Core of ARA 1530 Notary Document Planner (stdlib only, offline)."""
EXAMPLE={'documents': [{'name': 'Birth certificate copy', 'kind': 'certificate', 'copies': 2, 'pages': 1, 'fee': 48.5, 'status': 'ready', 'expiresInDays': 90}, {'name': 'Signature recognition', 'kind': 'signature', 'copies': 3, 'pages': 2, 'fee': 12.0, 'status': 'pending', 'expiresInDays': 365}, {'name': 'Property deed draft', 'kind': 'deed', 'copies': 1, 'pages': 14, 'fee': 890.0, 'status': 'pending', 'expiresInDays': 30}, {'name': 'Address proof copy', 'kind': 'copy', 'copies': 2, 'pages': 1, 'fee': 6.5, 'status': 'ready', 'expiresInDays': 12}]}

PAGE_FEE=2.5
def analyze(data):
    docs=data.get("documents") if isinstance(data,dict) else None
    if not isinstance(docs,list) or not docs: raise ValueError("documents must be a non-empty list")
    items=[]; total=0.0; ready=0; warnings=[]
    for d in docs:
        copies=int(d.get("copies",1)); pages=int(d.get("pages",1)); fee=float(d.get("fee",0))
        if copies<1 or pages<1 or fee<0: raise ValueError("copies/pages must be >=1 and fee >=0")
        cost=round(copies*(fee+pages*PAGE_FEE),2); total+=cost
        status=str(d.get("status","pending"))
        if status=="ready": ready+=1
        else: warnings.append(f"Pending: {d.get('name','document')} ({d.get('kind','document')}) — request/prepare before the registry visit.")
        exp=d.get("expiresInDays")
        if exp is not None and int(exp)<=30: warnings.append(f"Expiring soon: {d.get('name','document')} in {int(exp)} days — check validity with the registry.")
        items.append({"name":str(d.get("name","document")),"detail":f"{d.get('kind','document')} · {copies} copies · {pages} pages · R$ {cost:.2f}","status":status,"value":cost})
    total=round(total,2); score=round(100*ready/len(docs))
    return {"count":len(docs),"score":score,"metrics":[{"key":"total","value":f"{total:.2f}"},{"key":"ready","value":ready},{"key":"pending","value":len(docs)-ready}],"items":items,"warnings":warnings}
def demo_data(): return EXAMPLE

def chart_svg(data=None):
    s=analyze(data or demo_data()); items=s["items"]
    mx=max([abs(float(i["value"])) for i in items]+[1]); bars=""
    for i,it in enumerate(items):
        w=max(8,560*abs(float(it["value"]))/mx); y=70+i*64
        label=it["name"][:44].replace("&","&amp;").replace("<","&lt;")
        color="#a78bfa" if i%2==0 else "#f59e0b"
        bars+=f'<text x="30" y="{y+22}" fill="#dbeafe" font-size="17">{label}</text><rect x="30" y="{y+30}" width="{w:.1f}" height="18" rx="9" fill="{color}"/><text x="{40+w:.1f}" y="{y+45}" fill="#fff" font-size="16">{it["value"]}</text>\n'
    h=110+len(items)*64
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}"><rect width="760" height="{h}" fill="#070b14"/><text x="30" y="42" fill="#fff" font-size="24" font-weight="bold">ARA 1530 — Notary Document Planner</text>\n{bars}</svg>\n'
