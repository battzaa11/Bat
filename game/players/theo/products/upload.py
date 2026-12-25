import json,subprocess,sys,os,re
def curl(*a): return subprocess.run(["curl","-s",*a],capture_output=True,text=True).stdout
pid=sys.argv[1]; urls=[]
for fn in sys.argv[2:]:
    sz=os.path.getsize(fn)
    r=json.loads(curl("-X","POST","https://api.gumroad.com/v2/files/presign","-d","filename="+os.path.basename(fn),"-d",f"file_size={sz}"))
    p=r["parts"][0]
    h=subprocess.run(["curl","-s","-D","-","-o","/dev/null","-X","PUT","--data-binary","@"+fn,p["presigned_url"]],capture_output=True,text=True).stdout
    m=re.search(r'(?i)etag:\s*"?([^"\r\n]+)"?',h)
    if not m: print("PUT fail",h[:300]); sys.exit(1)
    body=json.dumps({"upload_id":r["upload_id"],"key":r["key"],"parts":[{"part_number":1,"etag":m.group(1)}]})
    curl("-X","POST","https://api.gumroad.com/v2/files/complete","-H","Content-Type: application/json","-d",body)
    urls.append(r["file_url"])
a=json.loads(curl("-X","PUT",f"https://api.gumroad.com/v2/products/{pid}",*sum([["-d","files[][url]="+u] for u in urls],[])))
print(a.get("success"),[(f["name"],f["size"]) for f in a["product"]["files"]])
