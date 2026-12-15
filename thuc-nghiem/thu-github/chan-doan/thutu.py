# CHE_DO=lai: dung thu tu lan 5; tron: tron ngau nhien bang HAT; macdinh: giu nguyen. GIEO=1: dat lai hat truoc moi ca
import hashlib, os, random
import pytest
from tcp_ga.junit import junit_id
CD, GIEO = os.environ["CHE_DO"], os.environ.get("GIEO") == "1"
@pytest.hookimpl(trylast=True)
def pytest_collection_modifyitems(items):
    if CD == "lai":
        vt={l.rstrip("\n"):i for i,l in enumerate(open(".github/thu-tu.txt"))}
        items[:]=sorted((x for x in items if junit_id(x.nodeid) in vt), key=lambda x: vt[junit_id(x.nodeid)])
    elif CD == "tron":
        random.Random(int(os.environ["HAT"])).shuffle(items)
    print("\nSO CA:", len(items), CD, "gieo" if GIEO else "khong gieo")
@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    if item.name == "test_isolated_nodes":
        print("\nTRANG THAI random:", hashlib.sha1(repr(random.getstate()).encode()).hexdigest()[:10])
    if GIEO:
        random.seed(0)
        import numpy as np; np.random.seed(0)
