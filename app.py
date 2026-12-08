import argparse,json
from html.parser import HTMLParser
from pathlib import Path

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title=False
        self.description=False
        self.h1=0
        self.images=0
        self.missing_alt=0
        self.lang=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="html": self.lang=bool(a.get("lang"))
        if tag=="title": self.title=True
        if tag=="meta" and a.get("name","").lower()=="description": self.description=bool(a.get("content"))
        if tag=="h1": self.h1+=1
        if tag=="img":
            self.images+=1
            self.missing_alt+=int("alt" not in a)
def audit(source):
    p=Audit()
    p.feed(source)
    return {k:getattr(p,k) for k in ("title","description","h1","images","missing_alt","lang")}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("file",type=Path)
    a=p.parse_args()
    print(json.dumps(audit(a.file.read_text(encoding="utf-8")),indent=2))
if __name__=="__main__": main()
