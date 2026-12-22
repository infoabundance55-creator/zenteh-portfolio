"""Render the public CVs after building the static pages. Requires Playwright."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
import shutil

ROOT = Path(__file__).resolve().parents[1]

def render(page, origin, route):
    page.goto(origin + '/' + route + '/')
    filename = page.locator('[download]').get_attribute('href').split('/')[-1]
    page.add_style_tag(path=ROOT / 'cv.css')
    page.evaluate("""route=>{
        const web2=route.endsWith('web2');
        document.body.classList.add(web2?'web2':'web3');
        document.querySelector('.intro h1').textContent=document.title.split(' | ')[1];
        const f=document.querySelector('footer');
        document.querySelector('header').after(f);
        f.style='width:100%;margin:3px 0';
        document.querySelector('.availability').style='margin-bottom:5px';
        const mark=document.querySelector('.mark');
        mark.textContent='Zen Teh  ·  Teh Hui Huang';
        mark.removeAttribute('href');
        document.querySelector('#contact a:last-child').textContent='linkedin.com/in/zenteh';
        const a=document.createElement("a");
        a.href=document.querySelector('[rel=canonical]').href;
        a.textContent='zenteh.vercel.app/'+route;
        f.querySelector('.tags').append(a);
        const work=document.querySelector('#work');
        document.querySelectorAll('#websites,.coding,.filters,.reading,#to-top').forEach(el=>el.remove());
        if(web2){
            work.before(document.querySelector('#experience'));
            work.before(document.querySelector('.skills'));
            document.querySelector('.role div').append(document.querySelector('#commerce p'));
            document.querySelector('#commerce').remove();
            document.querySelector('#creators').remove();
            work.querySelector('h2').textContent=route.startsWith('zh')?'广告成效  /  Zen Teh':'Campaign results  /  Zen Teh';
            work.append(document.querySelector('#meta'),document.querySelector('#google'));
        } else {
            work.before(document.querySelector('#experience'));
            for (const id of ['klk','agb','bitcherry','qday']) document.getElementById(id).remove();
        }
        work.querySelectorAll(".label").forEach((label,i)=>{label.textContent=String(i+1).padStart(2,"0")+label.textContent.slice(2)});
        for(const gallery of document.querySelectorAll('.gallery')){
            const imgs=Array.from(gallery.querySelectorAll('img')).filter(img=>img.src.includes('/results/'));
            gallery.replaceChildren(...imgs);
            imgs.forEach(img=>img.loading='eager');
        }
    }""", route)
    page.evaluate("Promise.all([document.fonts.ready, ...Array.from(document.querySelectorAll('.gallery img'), i=>i.decode())])")
    page.pdf(path=ROOT / 'cv' / filename,prefer_css_page_size=True,print_background=True)

if __name__ == '__main__':
    (ROOT / 'cv').mkdir(exist_ok=True)
    handler = partial(SimpleHTTPRequestHandler, directory=ROOT)
    with ThreadingHTTPServer(('127.0.0.1',0),handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever,daemon=True).start()
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
        page=browser.new_page()
        page.route("**/main.js", lambda route: route.fulfill(body="", content_type="text/javascript"))
        for route in ['web2','web3','zh/web2','zh/web3']:
            render(page, 'http://127.0.0.1:'+str(server.server_port), route)
        browser.close()
        server.shutdown()
