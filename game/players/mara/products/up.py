import json,subprocess,sys,os,re
def curl(*a):
    return subprocess.run(["curl","-s","-i" if False else "-s",*a],capture_output=True,text=True).stdout
def up(pid,fn):
    sz=os.path.getsize(fn)
    r=json.loads(curl("-X","POST","https://api.gumroad.com/v2/files/presign","-d","filename="+fn,"-d",f"file_size={sz}"))
    p=r["parts"][0]
    h=subprocess.run(["curl","-s","-D","-","-o","/dev/null","-X","PUT","--data-binary","@"+fn,p["presigned_url"]],capture_output=True,text=True).stdout
    m=re.search(r'(?i)etag:\s*"?([^"\r\n]+)"?',h)
    if not m: print("PUT fail",h[:300]); return
    etag=m.group(1)
    body=json.dumps({"upload_id":r["upload_id"],"key":r["key"],"parts":[{"part_number":1,"etag":etag}]})
    c=curl("-X","POST","https://api.gumroad.com/v2/files/complete","-H","Content-Type: application/json","-d",body)
    print("complete",c[:200])
    a=curl("-X","PUT",f"https://api.gumroad.com/v2/products/{pid}","-d","files[][url]="+r["file_url"])
    d=json.loads(a); print(d.get("success"),[ (f["name"],f["size"]) for f in d["product"]["files"]])
up(sys.argv[1],sys.argv[2])
