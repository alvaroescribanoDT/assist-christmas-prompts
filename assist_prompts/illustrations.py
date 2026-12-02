"""SVG illustration of the Christmas tree on the cover (Dynatrace palette). No dependencies."""
orn = [(200,120,"#C93FDB"),(160,190,"#3BACF0"),(240,200,"#49C2B3"),(120,270,"#5E28E5"),(210,268,"#C93FDB"),(285,285,"#3BACF0"),(90,320,"#49C2B3"),(170,325,"#1966FF"),(250,330,"#8D1CDC"),(310,320,"#49C2B3")]
orn_svg = "".join(f'<g class="bulb" style="animation:tw {2+i%3*.6:.1f}s ease-in-out infinite {i*.3:.1f}s"><circle cx="{x}" cy="{y}" r="13" fill="{c}" opacity=".22"/><circle cx="{x}" cy="{y}" r="7" fill="{c}"/></g>' for i,(x,y,c) in enumerate(orn))
tree = f'''<svg viewBox="0 0 400 420" role="img" aria-hidden="true"><defs>
<linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#49C2B3" stop-opacity=".55"/><stop offset="1" stop-color="#1966FF" stop-opacity=".35"/></linearGradient>
<linearGradient id="ts" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#49C2B3"/><stop offset=".5" stop-color="#5E28E5"/><stop offset="1" stop-color="#C93FDB"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter></defs>
<ellipse cx="200" cy="395" rx="150" ry="14" fill="#000" opacity=".25"/>
<rect x="178" y="340" width="44" height="46" rx="6" fill="#2B3960" stroke="rgba(255,255,255,.2)"/>
<polygon points="200,150 52,345 348,345" fill="url(#tg)" stroke="url(#ts)" stroke-width="2" stroke-linejoin="round"/>
<polygon points="200,92 82,250 318,250" fill="url(#tg)" stroke="url(#ts)" stroke-width="2" stroke-linejoin="round"/>
<polygon points="200,48 112,160 288,160" fill="url(#tg)" stroke="url(#ts)" stroke-width="2" stroke-linejoin="round"/>
{orn_svg}
<g><circle cx="200" cy="40" r="22" fill="#fff" opacity=".5" filter="url(#gl)"/><path d="M200 22l5.6 11.6 12.8 1.8-9.3 9 2.3 12.7L200 51l-11.4 6.1 2.3-12.7-9.3-9 12.8-1.8z" fill="#fff"/></g>
</svg>'''

TREE_SVG = tree
