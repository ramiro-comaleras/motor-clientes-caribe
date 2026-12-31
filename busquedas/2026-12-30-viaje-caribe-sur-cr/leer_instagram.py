import sys, re, json, subprocess, datetime, html
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1"
def ig(u):
    r=subprocess.run(["curl","-sL","--max-time","25","-A",UA,f"https://www.instagram.com/{u}/embed/"],capture_output=True,text=True)
    t=r.stdout
    o={"cuenta":u,"bytes":len(t)}
    m=re.search(r'followers_count\\?":\s*(\d+)',t) or re.search(r'edge_followed_by\\?":\{\\?"count\\?":(\d+)',t)
    if m: o["seguidores"]=int(m.group(1))
    ts=[int(x) for x in re.findall(r'taken_at_timestamp\\?":\s*(\d+)',t)]
    if ts: o["ultimo"]=datetime.datetime.utcfromtimestamp(max(ts)).strftime("%Y-%m-%d"); o["posteos_vistos"]=len(ts)
    m=re.search(r'full_name\\?":\s*\\?"(.*?)\\?"',t)
    if m: o["nombre"]=m.group(1)[:60]
    if "seguidores" not in o:
        m=re.search(r'([\d.,]+\s*[KkMm]?)\s*(?:followers|seguidores)',t)
        if m:o["seguidores_txt"]=m.group(1)
    return o
for u in sys.argv[1:]:
    print(json.dumps(ig(u),ensure_ascii=False))
