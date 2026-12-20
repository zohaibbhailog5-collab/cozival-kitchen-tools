"""Create deployable static pages using the GitHub Pages base URL."""
import argparse, pathlib, shutil, xml.etree.ElementTree as ET
from urllib.parse import urlparse
from html import escape
p=argparse.ArgumentParser()
p.add_argument('--base-url',required=True)
p.add_argument('--output',default='_site')
args=p.parse_args()
base=args.base_url.rstrip('/')+'/'
url=urlparse(base)
if url.scheme not in ('https','http') or not url.netloc or url.query or url.fragment:
    p.error('Use a full site URL, e.g. https://example.github.io/cozival-kitchen-tools/')
root=pathlib.Path(__file__).parent
out=pathlib.Path(args.output).resolve()
if out==root.resolve() or out==(root/'site').resolve() or out.exists():
    p.error('Output must be a new directory.')
shutil.copytree(root/'site',out)
paths=[]
for f in sorted(out.rglob('index.html')):
    rel=f.relative_to(out).parent.as_posix()
    loc=base+('' if rel=='.' else rel+'/')
    paths.append(loc)
    f.write_text(f.read_text().replace('<!-- canonical-insert -->',f'<link rel="canonical" href="{escape(loc,quote=True)}"><meta property="og:url" content="{escape(loc,quote=True)}">'))
ns='http://www.sitemaps.org/schemas/sitemap/0.9'
ET.register_namespace('',ns)
sitemap=ET.Element('{'+ns+'}urlset')
for loc in paths:
    entry=ET.SubElement(sitemap,'{'+ns+'}url')
    ET.SubElement(entry,'{'+ns+'}loc').text=loc
ET.ElementTree(sitemap).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
# For project sites, the host's root robots.txt controls crawling; submit sitemap directly.
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
print(f'Generated {len(paths)} canonical URLs and sitemap at {out}')
