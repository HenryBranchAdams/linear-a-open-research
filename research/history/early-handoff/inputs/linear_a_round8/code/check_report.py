"""Local HTML and browser QA; optional playwright dependency."""
from pathlib import Path
import json
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
class Links(HTMLParser):
 def __init__(self):super().__init__();self.hrefs=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a':
   h=dict(attrs).get('href')
   if h:self.hrefs.append(h)
def main():
 p=ROOT/'research/report.html';parser=Links();parser.feed(p.read_text())
 checks=[]
 for h in parser.hrefs:
  u=urlsplit(h)
  if not u.scheme and u.path:
   checks.append({'href':h,'exists':(p.parent/unquote(u.path)).resolve().exists()})
 if not all(x['exists'] for x in checks):raise AssertionError(checks)
 from playwright.sync_api import sync_playwright
 screenshots=ROOT.parent/'linear_a_round8_qa';screenshots.mkdir(exist_ok=True)
 views=[]
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
  for name,w,h in [('desktop',1440,1080),('mobile',390,844)]:
   page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
   page.set_content(p.read_text(encoding='utf-8'),wait_until='load')
   dimensions=page.evaluate('({viewport:innerWidth,document:document.documentElement.scrollWidth})')
   assert dimensions['document']<=dimensions['viewport'],dimensions
   assert page.locator('table').count()==5
   page.screenshot(path=str(screenshots/(name+'.png')),full_page=False)
   # Local specialist fresh pass can inspect the matching table separately.
   if name=='desktop':
    page.locator('table').first.scroll_into_view_if_needed()
    page.screenshot(path=str(screenshots/'match_table.png'),full_page=False)
   views.append({'view':name,**dimensions,'table_count':page.locator('table').count(),'passes':True})
   page.close()
  browser.close()
 out={'local_links':checks,'browser_views':views,'external_sources_not_rechecked_by_browser':True,'rendering':'HTML supplied directly; file URL navigation was blocked; relative links checked on disk',
      'screenshot_directory_outside_bundle':str(screenshots)}
 (ROOT/'results/report_qa.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
