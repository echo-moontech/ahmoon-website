# -*- coding: utf-8 -*-
"""Mix-style SEO titles: primary term + supplier identity + selling point.
Only rewrites EN (default) title — static <title> and i18n en.pageTitle where present.
Descriptions already carry factory/MOQ/sample hooks, left untouched.
"""
import io, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
# filename -> new EN title (primary keyword + supplier/factory + hook, ~55-62 chars)
TITLES = {
    # product pages
    "products/D-15.html": "D-15 ETAS Crosslinker Supplier | Acetoxy RTV-1, Free Sample",
    "products/D5.html": "D5 Cyclopentasiloxane Supplier | CAS 541-02-6, Free Sample",
    "products/KH-550.html": "KH-550 Silane Coupling Agent | China Supplier, Free Sample",
    "products/KH-560.html": "KH-560 Epoxy Silane Coupling Agent | Supplier, Free Sample",
    "products/KH-570.html": "KH-570 Methacryloxy Silane | China Supplier, Free Sample",
    "products/M-1401.html": "M-1401 Cyclopentasiloxane Blend | Supplier, Free Sample",
    "products/M-E610.html": "M-E610 RTV-2 Silicone Rubber Supplier | FDA Grade, Free Sample",
    "products/dimethyl-silicone-oil.html": "Dimethyl Silicone Oil (PDMS) Supplier | 100-10,000 cst, Free Sample",
    "products/hmds.html": "HMDSO Hexamethyldisiloxane Supplier | CAS 107-46-0, Free Sample",
    "products/hydroxy-silicone-oil.html": "Hydroxy Silicone Oil 107 Supplier | RTV & Textile, Free Sample",
    "products/methyl-phenyl-silicone-oil.html": "Methyl Phenyl Silicone Oil Supplier | High-Temp Fluid, Free Sample",
    "products/octyltriethoxysilane.html": "Octyltriethoxysilane Supplier | Hydrophobic Silane, Free Sample",
    "products/opsz9150.html": "OPSZ9150 Polysilazane Resin Supplier | 9H Coating, Free Sample",
    "products/platinum-catalyst.html": "Karstedt Platinum Catalyst Supplier | 8000ppm, Free Sample",
    "products/vinyl-silicone-oil.html": "Vinyl Silicone Oil Supplier | LSR & HTV Grade, Free Sample",
    # article pages — keep technical intent, add supplier/authority hook
    "articles/kh-550-3-aminopropyltriethoxysilane.html": "KH-550 Silane Coupling Agent: Uses, TDS & Free Sample | MOON Tech",
    "articles/kh-560-epoxy-silane-technical-guide.html": "KH-560 Epoxy Silane: Uses, TDS & Free Sample | MOON Tech",
    "articles/kh-570-methacryloxy-silane-technical-guide.html": "KH-570 Methacryloxy Silane: Uses, TDS & Free Sample | MOON Tech",
    "articles/hmdso-hexamethyldisiloxane-technical-guide.html": "HMDSO Hexamethyldisiloxane: Uses, Specs & Free Sample | MOON Tech",
    "articles/d5-decamethylcyclopentasiloxane-technical-guide.html": "D5 Cyclopentasiloxane (CAS 541-02-6): Specs, COA & Free Sample",
    "articles/phenyl-methyl-silicone-oil-technical-guide.html": "Methyl Phenyl Silicone Oil: Grades, COA & Free Sample | MOON Tech",
    "articles/silicone-oil-201-107-vinyl-technical-guide.html": "Silicone Oil 201/107/Vinyl: Specs, COA & Free Sample | MOON Tech",
    "articles/silicone-oil-selection-guide.html": "Silicone Oil Selection Guide: Viscosity & Types | MOON Tech",
    "articles/how-to-use-silane-coupling-agents.html": "How to Use Silane Coupling Agents: 4 Methods & Dosage | MOON Tech",
    "articles/kh-550-vs-kh-560-vs-kh-570.html": "KH-550 vs KH-560 vs KH-570: Which Silane to Choose | MOON Tech",
    "articles/dimethyl-vs-methyl-phenyl-silicone-oil.html": "Dimethyl vs Methyl Phenyl Silicone Oil: Compared | MOON Tech",
    "articles/karstedt-platinum-catalyst-technical-guide.html": "Karstedt Platinum Catalyst: Specs, Dosage & Free Sample | MOON Tech",
}

def esc(s):
    return s.replace('&', '&amp;')

for rel, title in TITLES.items():
    path = os.path.join(BASE, rel)
    if not os.path.exists(path):
        print("MISSING", rel); continue
    s = io.open(path, encoding='utf-8').read()
    orig = s
    et = esc(title)
    # 1) static <title ...>...</title>
    def repl_title(m):
        return m.group(1) + et + '</title>'
    s, n1 = re.subn(r'(<title[^>]*>).*?</title>', repl_title, s, count=1, flags=re.S)
    # 2) i18n en pageTitle: replace FIRST occurrence inside an en:{...} block
    # en block is the first object after const i18n / translations = { en: {
    n2 = 0
    m = re.search(r'(\ben\s*:\s*\{)', s)
    if m:
        start = m.end()
        seg = s[start:]
        pm = re.search(r'(pageTitle\s*:\s*")([^"]*)(")', seg)
        if pm:
            s = s[:start] + seg[:pm.start(2)] + title + seg[pm.end(2):]
            n2 = 1
    if s != orig:
        io.open(path, 'w', encoding='utf-8', newline='\n').write(s)
        print(f"OK {rel}  static={n1} i18n={n2}  len={len(title)}")
    else:
        print(f"SKIP (unchanged) {rel}")
