"""Serves the Google fonts from ../../fonts so the browser tests run offline."""
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent.parent
L=[('Alegreya Sans',w,f'alegreya-sans-latin-{w}-normal.woff2') for w in (500,700,800,900)]+[('Grenze Gotisch',700,'grenze-gotisch-latin-700-normal.woff2'),('Jacquard 24',400,'jacquard-24-latin-400-normal.woff2')]
CSS=''.join("@font-face{font-family:'%s';font-weight:%s;src:url(https://fonts.gstatic.com/%s)}"%x for x in L)
def fonts(g):
    g.route('https://fonts.googleapis.com/**',lambda r:r.fulfill(body=CSS,content_type='text/css'))
    g.route('https://fonts.gstatic.com/**',lambda r:r.fulfill(path=str(R/'fonts'/r.request.url.split('/')[-1]),content_type='font/woff2',headers={'access-control-allow-origin':'*'}))
