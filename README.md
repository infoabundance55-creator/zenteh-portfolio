# Zen Teh portfolio

Static HTML, CSS and JavaScript. The default homepage and /web2/ present digital marketing work. /web3/ presents community and partnerships. Chinese pages are under /zh/web2/ and /zh/web3/.

Edit the shared content and templates in build.py and run `python3 build.py`. All five generated pages are checked in, so the host needs no build step. Use `python3 -m http.server 8191 --bind 127.0.0.1` to test locally.

The four public PDFs are generated separately. To refresh them, install Python Playwright and Chromium, ensure a Simplified Chinese system font is available, then run `python3 tools/make_cv.py`. Check the PDFs for page breaks and private details. The Web2 PDFs should be two pages with the campaign screenshots on page two. Web3 should be one page. Only include redacted ad reports in img/results/. Do not place private application documents in this repository.

Website previews are available at /web2/#websites and /web3/#websites. Desktop and mobile captures live in img/sites. All cases are expanded by default. Direct case links include /web2/#messenger, /web2/#google, /web2/#meta and /web3/#abelian. Replace the domain in build.py if hosting elsewhere.
