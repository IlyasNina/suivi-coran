import json
CA='cclsa'; CB='cclsb'
def prof(name,av,cls,marks,extra=None,cur=None):
    return {"name":name,"kind":"adult","avatar":av,"marks":marks,"done":{},"fresh":{},"extra":extra or [],"loop":{"n":7,"start":"2024-01-01"},"levels":{},"cur":cur or {},"fragLv":{},"cls":cls}
def juz(v_from=78,skip=()):
    return {f"s{s}":"v" for s in range(v_from,115) if s not in skip}
def en_state(with_A=True):
    P={"pamina":{"name":"أمينة","kind":"adult","avatar":"femme-f","marks":{"s1":"v"},"done":{},"fresh":{},"extra":[],"loop":{"n":7,"start":"2024-01-01"},"levels":{},"cur":{},"fragLv":{}}}
    order=["pamina"]; classes=[]
    if with_A:
        classes.append({"id":CA,"name":"الأحد ٩ صباحا","live":"https://zoom.us/j/123"})
        m=juz(90); m.update({"s1":"v"}); P["psofia"]=prof("صوفيا","femme-c",CA,m)
        m=juz(100); m.update({"s1":"v","s99":"e"}); P["pfatima"]=prof("فاطمة","femme-f",CA,m,cur={"s99":3})
        m=juz(108); m.update({"s1":"v","s107":"e"}); P["pyasmine"]=prof("ياسمين","fille-c",CA,m,cur={"s107":2})
        order+=["psofia","pfatima","pyasmine"]
    return {"v":2,"updatedAt":1,"createdAt":1,"backupAt":1765000000000,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":order,"profiles":P,"classes":classes,"groups":[],"teacher":1}
