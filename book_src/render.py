import sys
from playwright.sync_api import sync_playwright
src,out=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    import os, shutil
    exe = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    b=p.chromium.launch(**({"executable_path": exe} if exe else {})); pg=b.new_page(); pg.goto("file://"+src); pg.wait_for_timeout(800)
    pg.pdf(path=out,prefer_css_page_size=True,print_background=True)
    b.close()
