import datetime
CLOCK="2026-12-07T09:00:00"
def rich_marks():
    m={"s1":"v"}
    for p in range(2,26): m[f"b{p}"]="v"
    m["b7"]="o"; m["b12"]="o"
    for s in range(79,115): m[f"s{s}"]="v"
    m["s83"]="o"; m["s88"]="o"
    return m
def rich_state():
    import engine
    s=engine.demo_state(rich_marks())
    t=int(datetime.datetime.fromisoformat(CLOCK).timestamp()*1000)-2*86400000
    s["profiles"]["pamina"]["fresh"]={"b24":t,"b25":t}
    s["settings"]["fo"]=3
    return s
