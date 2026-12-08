from app import audit
def test_audit():
    r=audit('<html lang="en"><title>Test</title><h1>Hello</h1><img src="a"><img alt="">')
    assert r["title"] and r["lang"]
    assert r["missing_alt"]==1 and r["h1"]==1
