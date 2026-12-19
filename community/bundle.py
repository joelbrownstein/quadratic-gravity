"""Build a portable Python publisher from reviewed, tracked teaching sources."""
from pathlib import Path
import argparse
import json
import pprint

root = Path(__file__).resolve().parent


def build(out):
    spaces = json.loads((root/'spaces.json').read_text(encoding='utf-8'))
    pages = {s:(root/'pages'/(s+'.md')).read_text(encoding='utf-8')
             for _, *slugs in spaces.values() for s in slugs}
    code = (root/'bridge.py').read_text(encoding='utf-8')
    def replace(src, dest):
        nonlocal code
        if code.count(src)!=1:
            raise ValueError('Review bundle template for '+src)
        code=code.replace(src,dest)
    replace("SPACES = json.loads((ROOT / 'spaces.json').read_text())",
            'SPACES = '+pprint.pformat(spaces,sort_dicts=False)+'\n')
    replace("SITE_CONTENT = json.loads((ROOT / 'site.json').read_text(encoding='utf-8'))",
            'SITE_CONTENT = '+pprint.pformat(json.loads((root/'site.json').read_text(encoding='utf-8')),sort_dicts=False)+'\n')
    replace("HOMES = json.loads((ROOT / 'overviews.json').read_text(encoding='utf-8'))",
            'HOMES = '+pprint.pformat(json.loads((root/'overviews.json').read_text(encoding='utf-8')),sort_dicts=False)+'\n')
    replace("(ROOT / 'pages' / (slug + '.md')).read_text()", "PAGES[slug]")
    replace("(ROOT/'reader.html').read_text()", "READER")
    replace("if __name__ == '__main__':",
            "PAGES = "+pprint.pformat(pages,sort_dicts=False,width=110)+
            "\nREADER = "+repr((root/'reader.html').read_text(encoding='utf-8'))+
            "\n\nif __name__ == '__main__':")
    code = "#!/usr/bin/env python3\n" + code
    compile(code,str(out),'exec')
    out.write_text(code,encoding='utf-8')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    build(parser.parse_args().output)
