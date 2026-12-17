"""Building blocks for the retreat pages. Content lives in tools/build_retreats.py."""
import html as _h

def svg(d, w="1.5", extra=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{d}</svg>'

I = {k: svg(v) for k, v in {
    "leaf": '<path d="M5 19C5 10 10 5 20 4c0 10-5 15-13 14"/><path d="M4 21c3-6 6-9 10-11"/>',
    "heart": '<path d="M12 20s-7-4.6-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.4-7 10-7 10Z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/>',
    "sunrise": '<path d="M3 18h18M6 18a6 6 0 0 1 12 0M12 4v4M9.5 6.5 12 4l2.5 2.5"/>',
    "moon": '<path d="M19 14.5A8 8 0 1 1 9.5 5a6.5 6.5 0 0 0 9.5 9.5Z"/>',
    "compass": '<circle cx="12" cy="12" r="8.5"/><path d="m15.5 8.5-2 5-5 2 2-5Z"/>',
    "fire": '<path d="M12 21c4 0 6.5-2.6 6.5-6 0-4.5-4.5-6-4-11-3.5 1.5-5 4.5-4.5 7.5C8.5 11 8 9.8 8 8.5 6.5 10 5.5 12.3 5.5 15c0 3.4 2.5 6 6.5 6Z"/>',
    "people": '<circle cx="9" cy="9" r="3"/><circle cx="16.5" cy="10" r="2.3"/><path d="M3.5 19c.4-3.3 2.6-5 5.5-5s5.1 1.7 5.5 5M16 14.7c2.6 0 4.2 1.5 4.5 4.3"/>',
    "shield": '<path d="M12 3.5 19 6v5.5c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6Z"/>',
    "chart": '<path d="M4 20V5M4 20h16M8 16v-4M12 16V8M16 16v-6"/>',
    "brief": '<rect x="4" y="8" width="16" height="11" rx="2"/><path d="M9 8V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v2M4 13h16"/>',
    "star": '<path d="m12 4 2.4 5.2 5.6.6-4.2 3.8 1.2 5.6L12 16.3 7 19.2l1.2-5.6L4 9.8l5.6-.6Z"/>',
    "water": '<path d="M3 9c3-2.5 6-2.5 9 0s6 2.5 9 0M3 15c3-2.5 6-2.5 9 0s6 2.5 9 0"/>',
    "mount": '<path d="m3 19 6.5-11 4 6.5 2-3L21 19Z"/>',
    "bowl": '<path d="M4 11h16a8 8 0 0 1-16 0ZM9 20h6"/><path d="m11 11 1.5 3-1 2.5"/>',
    "camera": '<rect x="3.5" y="7.5" width="17" height="12" rx="2"/><circle cx="12" cy="13.5" r="3.3"/><path d="m8.5 7.5 1.3-2.5h4.4l1.3 2.5"/>',
    "eye": '<path d="M3 12c2.5-4 5.5-6 9-6s6.5 2 9 6c-2.5 4-5.5 6-9 6s-6.5-2-9-6Z"/><circle cx="12" cy="12" r="2.6"/>',
    "book": '<path d="M12 6.5C10 5 7.5 4.5 4.5 4.5v13c3 0 5.5.5 7.5 2 2-1.5 4.5-2 7.5-2v-13c-3 0-5.5.5-7.5 2ZM12 6.5v13"/>',
    "door": '<path d="M6 20V5.5A1.5 1.5 0 0 1 7.5 4h9A1.5 1.5 0 0 1 18 5.5V20M4 20h16M14.5 12.5v.1"/>',
    "shell": '<path d="M12 20 5 11a7 7 0 0 1 14 0ZM12 20V4M12 20 8 5.5M12 20l4-14.5"/>',
    "pyramid": '<path d="M3 19 12 5l9 14ZM12 5l3 14"/>',
    "boat": '<path d="M4 15h16l-2.5 4h-11ZM12 15V4c4 1.5 6 4.5 6.5 8H12"/>',
    "temple": '<path d="M4 8h16M5.5 5h13L20 8M4 8l1.5-3M6.5 8v10M10.5 8v10M13.5 8v10M17.5 8v10M4 20h16M4.5 18h15"/>',
    "dune": '<path d="M3 18c4 0 5-8 9-8s4 5 9 5M3 18h18"/><circle cx="18" cy="6.5" r="1.8"/>',
    "rock": '<path d="M5 19h14M8 19c0-4-2.5-5-1.5-9S11 5 14 6s4 4 2.5 6.5-1.5 3.5-1 6.5"/>',
    "town": '<path d="M4 20V10l4-3 4 3v10M12 20v-7h8v7M3 20h18M7 13h2M15.5 16.5h1.5"/>',
    "tree": '<path d="M12 21v-7M12 14c-4 0-6-2-6-4.7C6 6.5 8.5 4 12 4s6 2.5 6 5.3C18 12 16 14 12 14Z"/>',
    "way": '<path d="M12 21v-5M6 5h10l3 3-3 3H6ZM12 11v5"/>',
    "cathedral": '<path d="M5 20V9l2-4 2 4v11M15 20V9l2-4 2 4v11M9 12l3-3 3 3M3.5 20h17M11 20v-3.5h2V20"/>',
    "cup": '<path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5ZM16 10.5h1.5a2.2 2.2 0 0 1 0 4.5H16M8.5 6V4M12 6V4"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "prev": '<path d="m15 6-6 6 6 6"/>', "next": '<path d="m9 6 6 6-6 6"/>',
}.items()}

# each curve: points at x = 0..1440; drawn at the exact size it is shown (1440 x 52, hero 1440 x 78)
CURVES = [[30, 46, 24, 8, 18, 30, 16, 22], [16, 40, 30, 36, 16, 10, 26, 34], [34, 24, 40, 18, 12, 34, 30, 16]]
def curve(n, h=52, up=False):
    """colour fills the top down to the curve, or with up=True the bottom up to it"""
    ys = [y * h / 52 for y in CURVES[n % 3]]; ys = [h - y for y in ys] if up else ys
    st = 1440 / (len(ys) - 1); P = [(k * st, y) for k, y in enumerate(ys)]
    e = h if up else 0; d = f"M0 {e}V{P[0][1]:.1f}"
    for k in range(len(P) - 1):
        a, b = P[k], P[k + 1]; p0 = P[max(0, k - 1)]; p3 = P[min(len(P) - 1, k + 2)]
        d += f"C{a[0]+(b[0]-p0[0])/6:.1f} {a[1]+(b[1]-p0[1])/6:.1f} {b[0]-(p3[0]-a[0])/6:.1f} {b[1]-(p3[1]-a[1])/6:.1f} {b[0]:.1f} {b[1]:.1f}"
    return d + f"V{e}Z"
COL = dict(white="#FFFFFF", grey="#F4F4F4", cream="#F7F4EC", sand="#EDE7D9", slate="#2D353A")

def wave(c, n=0, bottom=False, h=52):
    st = ' style="top:auto;bottom:-1px"' if bottom else ''
    return f'<svg class="wv" viewBox="0 0 1440 {h}" preserveAspectRatio="none" aria-hidden="true"{st}><path d="{curve(n, h, bottom)}" fill="{COL[c]}"/></svg>'

PREF = dict(facts=["white"], philosophy=["grey", "white", "cream"], who=["cream", "grey"], cta=["white", "grey", "cream"], tabs=["grey", "white", "cream"],
            big=["cream", "white", "grey"], fac=["grey", "white", "cream"], stay=["white", "cream", "grey"], inc=["cream", "white", "grey"], invest=["slate"], form=["grey", "cream"],
            faq=["white", "cream"], upcoming=["sand"], zz=["grey", "cream"], xp=["white", "cream", "grey"], fan=["white", "cream", "grey"], themes=["cream", "white", "grey"],
            words=["cream", "grey", "white"], route=["grey", "cream"], arc=["cream", "grey"], method=["grey", "cream"], dirs=["cream", "grey"], home=["cream", "grey"])

class Page:
    def __init__(s, slug, d): s.slug, s.d, s.out, s.prev, s.n, s.hid = slug, d, [], None, 0, 0
    def img(s, n, alt="", cls="", pos="", eager=False):
        p = n if "/" in n else f"{s.slug}/{n}"
        c = f' class="{cls}"' if cls else ''
        st = f' style="object-position:{pos}"' if pos else ''
        return f'<img{c} src="img/retreats/{p}.jpg" alt="{_h.escape(alt, quote=True)}"{"" if eager else " loading=" + chr(34) + "lazy" + chr(34)}{st}>'
    def head(s, ey, h, ld="", tag="h2"):
        s.hid += 1; s.cur = f"h{s.hid}"
        return f'<div class="ph2 rv"><p class="ey">{ey}</p><{tag} class="sh" id="{s.cur}">{h}</{tag}>' + (f'<p class="ld">{ld}</p>' if ld else '') + '</div>'
    def sec(s, kind, body, name, id="", cls="", label=""):
        """photo=True bands pass kind 'photo'"""
        s.out.append(dict(kind=kind, body=body, name=name, id=id, cls=cls, label=label))
    def btns(s, a="Reserve my place", b="Talk to us", hb="contact.html", fill="btn-o"):
        x = f'<a class="btn {fill}" href="#enquire">{a}</a>' if a else ''
        return x + (f'<a class="btn btn-w" href="{hb}">{b}</a>' if b else '')

    # ---- sections
    def hero(s, ey, h, sub, when="", alt="", a="Reserve my place", pos=""):
        s.sec("hero", f'''{s.img("hero", alt, "abs", pos, True)}<div class="shade"></div>
  <div class="in"><p class="ey">{ey}</p><h1>{h}</h1><p class="sub">{sub}</p>{f'<p class="when">{when}</p>' if when else ''}<div class="btns">{s.btns(a)}</div></div>''', "HERO")
    def facts(s, items, ey="", h="", ld=""):
        hd = s.head(ey, h, ld) if h else ''
        s.sec("facts", f'<div class="wrap">{hd}<ul class="rv">' + "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in items) + '</ul></div>', "FACT STRIP", cls="fx", label="" if h else "Key facts")
    def philosophy(s, ey, h, paras, alt="", video=""):
        s.hid += 1; s.cur = f"h{s.hid}"
        media = f'<img class="abs" src="img/retreats/{s.slug}/film.jpg" alt=""><video class="abs" src="{video}" poster="img/retreats/{s.slug}/film.jpg" muted loop playsinline preload="metadata" aria-label="{alt}"></video>' if video else s.img("philosophy", alt, "abs")
        pp = '<button class="pp" type="button" aria-label="Pause the film"></button>' if video else ''
        s.sec("philosophy", f'''<div class="wrap"><div class="pcard2 rv">{media}<div class="shade"></div><div><p class="ey">{ey}</p><h2 id="{s.cur}">{h}</h2><span class="rule"></span>{"".join(f'<p class="tx">{p}</p>' for p in paras)}</div>{pp}</div></div>''', "PHILOSOPHY")
    def who(s, ey, h, ld, cards, note="", btn="Reserve my place"):
        c = "".join(f'<article class="rv d{k}">{s.img(f"who{k+1}", a)}<span class="ic">{I[i]}</span><h3>{t}</h3><p>{p}</p></article>' for k, (i, t, p, a) in enumerate(cards))
        s.sec("who", f'<div class="wrap">{s.head(ey, h, ld)}<div class="who">{c}</div>{f"<p class=wnote>{note}</p>".replace("class=wnote", chr(99)+"lass=" + chr(34) + "wnote" + chr(34)) if note else ""}' + (f'<div class="mid"><a class="btn btn-fill" href="#enquire">{btn}</a></div>' if btn else '') + '</div>', "WHO IT IS FOR")
    def cta(s, n, ey, h, ln, a="Reserve my place", b="Talk to us"):
        s.hid += 1; s.cur = f"h{s.hid}"
        s.sec("cta", f'<div class="wrap"><div class="ct rv">{s.img(f"cta{n}", "", "abs")}<div class="shade"></div><div><p class="ey">{ey}</p><h2 id="{s.cur}">{h}</h2><p class="ln">{ln}</p><div class="btns">{s.btns(a, b, fill="btn-fill")}</div></div></div></div>', "CALL TO ACTION")
    def tabs(s, ey, h, ld, items, unit, name, quote=None, banner=True, alt="", motifs=None):
        s.hid += 1; s.cur = f"h{s.hid}"; n = len(items); pid = f"t{s.hid}"
        top = f'<div class="bn rv">{s.img("banner", alt, "abs")}<div class="shade"></div><div class="in"><p class="ey">{ey}</p><h2 id="{s.cur}">{h}</h2><p>{ld}</p></div></div>' if banner else s.head(ey, h, ld)
        tl = "".join(f'<button type="button" role="tab" id="{pid}-{k}" aria-controls="{pid}p-{k}" aria-selected="{"true" if k == 0 else "false"}"><i>{k+1:02d}</i>{t[0]}</button>' for k, t in enumerate(items))
        pn = ""
        for k, (t, sub, tx) in enumerate(items):
            nx = f'Next: {items[k+1][0]} →' if k < n - 1 else 'Back to the start ↺'
            mo = f'<span class="mo" aria-hidden="true">{motifs[k]}</span>' if motifs else ''
            pn += f'<div class="vp{" on" if k == 0 else ""}" role="tabpanel" id="{pid}p-{k}" aria-labelledby="{pid}-{k}">{mo}<p class="k">{unit[k] if isinstance(unit, list) else unit + " " + WORD[k]}</p><h3>{t}</h3>' + (f'<p class="s">{sub}</p>' if sub else '') + "".join(f'<p class="tx">{x}</p>' for x in ([tx] if isinstance(tx, str) else tx)) + f'<button class="nx" type="button" data-go="{(k+1) % n}">{nx}</button></div>'
        qe = f'<div class="qe rv"><i></i><blockquote>“{quote[0]}”</blockquote><span>{quote[1]}</span></div>' if quote else ''
        s.sec("tabs", f'<div class="wrap">{top}<div class="vt rv"><div role="tablist" aria-orientation="vertical" aria-label="{name.title()}">{tl}</div><div>{pn}</div></div>{qe}</div>', name)
    def big(s, ey, h, ld, cards, name, pre="b", auto=False):
        sl = "".join(f'<div class="slide">{s.img(f"{pre}{k+1}", t)}<div class="bar"><b>{t}</b><span>{p}</span></div></div>' for k, (t, p) in enumerate(cards))
        s.sec("big", f'<div class="wrap">{s.head(ey, h, ld)}</div><div class="cflow rv" tabindex="0" role="group" aria-label="{h}"{" data-auto=" + chr(34) + "6000" + chr(34) if auto else ""}><div class="stage">{sl}</div><div class="nav"><button type="button" data-prev aria-label="Previous">{I["prev"]}</button><button type="button" data-next aria-label="Next">{I["next"]}</button></div><div class="dots"></div></div>', name, cls="big")
    def facil(s, ey, h, ld, ppl):
        o = ""
        for k, (im, nm, role, tx, q) in enumerate(ppl):
            nxt = f'<div class="nx2"><div><small>Upcoming retreat</small><b>{s.d["short"]}</b><span>{s.d["card"]}</span></div><a class="btn btn-fill" href="#enquire">Reserve my place</a></div>'
            o += f'<article class="fp{" r" if k % 2 else ""} rv"><div class="l">{s.img(im, nm)}{nxt}</div><div><h3>{nm}</h3><p class="ro">{role}</p>{"".join(f"<p class={chr(34)}tx{chr(34)}>{t}</p>" for t in tx)}{f"<p class={chr(34)}q{chr(34)}>“{q}”</p>" if q else ""}</div></article>'
        s.sec("fac", f'<div class="wrap">{s.head(ey, h, ld)}<div class="fc">{o}</div></div>', "FACILITATORS")
    def stay(s, blocks, h=None, ld="", ey="", name="STAY"):
        hd = s.head(ey, h, ld) if h else ''; o = ""
        for k, (im, alt, e, t, tx, btn, href, mp) in enumerate(blocks):
            if not h and k == 0: s.hid += 1; s.cur = f"h{s.hid}"
            tg = "h3" if h or k else "h2"
            o += f'<div class="st{" r" if k % 2 else ""} rv"><div class="im">{s.img(im, alt)}{MAP.replace("NAME", mp) if mp else ""}</div><div><p class="ey">{e}</p><{tg}{"" if h or k else f" id={chr(34)}{s.cur}{chr(34)}"}>{t}</{tg}>{"".join(f"<p class={chr(34)}tx{chr(34)}>{x}</p>" for x in tx)}{f"<a class={chr(34)}btn{chr(34)} href={chr(34)}{href}{chr(34)}>{btn}</a>" if btn else ""}</div></div>'
        s.sec("stay", f'<div class="wrap">{hd}{o}</div>', name, id="stay")
    def card(s, im, t, p):
        return f'<button class="rc" type="button" aria-expanded="false">{s.img(im, "", "abs")}<span class="lb"><b>{t}</b><i>{I["plus"]}</i></span><span class="mr"><b>{t}</b><span>{p}</span></span></button>'
    def inc(s, ey, h, ld, cards, also, out, btn=""):
        assert len(cards) == 7, (s.slug, len(cards))
        c = "".join(s.card(f"i{k+1}", t, p) for k, (t, p) in enumerate(cards))
        s.sec("inc", f'<div class="wrap">{s.head(ey, h, ld)}</div><div class="mq rv" role="group" aria-label="What is included"><div class="tr">{c}</div></div><div class="wrap">' + (f'<p class="als"><b>Also included:</b> {also}</p>' if also else '') + f'<p class="als"><b>Not included:</b> {out}</p>' + (f'<div class="mid"><a class="btn btn-fill" href="#enquire">{btn}</a></div>' if btn else '') + '</div>', "INCLUSIONS")
    def fan(s, ey, h, ld, cards, pre, name):
        s.sec("fan", f'<div class="wrap">{s.head(ey, h, ld)}<div class="fan rv">' + "".join(s.card(f"{pre}{k+1}", t, p) for k, (t, p) in enumerate(cards)) + '</div></div>', name)
    def invest(s, ey, h, ld, sets, pts, btn="Reserve my place", note=""):
        tb = '<div class="tabs" role="tablist" aria-label="Rates">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}">{n}</button>' for k, (n, _) in enumerate(sets)) + '</div>' if len(sets) > 1 else ''
        o = ""
        for k, (_, cs) in enumerate(sets):
            o += f'<div class="set{" on" if k == 0 else ""}">'
            for c in cs:
                tg = f'<span class="tg">{c["tag"]}</span>' if c.get("tag") else ''
                body = '<dl>' + "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c["rows"]) + '</dl>' if "rows" in c else f'<span class="am">{c["am"]}</span><span class="pe">{c.get("per", "per person")}</span>'
                o += f'<div class="pr{" up" if c.get("tag") else ""}">{tg}<h3>{c["t"]}</h3>{body}</div>'
            o += '</div>'
        s.sec("invest", f'<div class="wrap iv">{s.head(ey, h, ld)}{tb}{o}<ul class="pts">{"".join(f"<li><i></i>{p}</li>" for p in pts)}</ul><div class="mid"><a class="btn btn-o btn-lg" href="#enquire">{btn}</a></div></div>{note}', "INVESTMENT", id="investment")
    def quote(s, h, q, who, tint=False, btns=False, note=""):
        hh = f'<h2>{h}</h2>' if h else ''
        if tint: s.sec("tint", f'<div class="in rv"><i></i><blockquote>“{q}”</blockquote><span>{who}</span></div>{note}', "QUOTE", label="Quote")
        else: s.sec("photo", f'{s.img("q", "", "abs")}<div class="shade"></div><div class="in rv">{hh}<blockquote>“{q}”</blockquote><span>{who}</span></div>{note}', "QUOTE", label="Quote")
    def themes(s, ey, h, ld, cards, name):
        s.sec("themes", f'<div class="wrap">{s.head(ey, h, ld)}<div class="th">' + "".join(f'<article class="rv d{k}"><div class="hd"><b>{t}</b><span>{a}</span></div>{s.img(f"a{k+1}", t)}<p>{p}</p></article>' for k, (t, a, p) in enumerate(cards)) + '</div></div>', name)
    def zigzag(s, ey, h, ld, steps, name, btn="", id=""):
        o = ""
        for k, (d, w, t, p, alt) in enumerate(steps):
            b = f'<span class="d"><small>Day</small><b>{d}</b></span>' if d else '<span class="d dot"></span>'
            o += f'<li class="rv">{s.img(f"t{k+1}", alt)}{b}<div class="t">{f"<p class={chr(34)}w{chr(34)}>{w}</p>" if w else ""}<h3>{t}</h3><p>{p}</p></div></li>'
        s.sec("zz", f'<div class="wrap">{s.head(ey, h, ld)}<ol class="zz"><span class="ln" aria-hidden="true"></span>{o}</ol>' + (f'<div class="mid"><a class="btn btn-fill" href="#enquire">{btn}</a></div>' if btn else '') + '</div>', name, id=id)
    def panels(s, ey, h, ld, items, name):
        s.sec("xp", f'<div class="wrap">{s.head(ey, h, ld)}<div class="xp rv">' + "".join(f'<button type="button" aria-expanded="{"true" if k == 0 else "false"}"{" class=" + chr(34) + "on" + chr(34) if k == 0 else ""}>{s.img(f"x{k+1}", "", "abs")}<span class="sd"></span><span class="v" aria-hidden="true">{t}</span><span class="o"><b>{t}</b><span>{p}</span></span></button>' for k, (t, p) in enumerate(items)) + '</div></div>', name)
    def words(s, ey, h, ld, items, note=""):
        s.sec("words", f'<div class="wrap">{s.head(ey, h, ld)}<div class="gw">' + "".join(f'<figure class="rv d{k}{" tbc" if w.startswith("[") else ""}"><blockquote>{q if q.startswith("[") else "“" + q + "”"}</blockquote><figcaption>{w}</figcaption></figure>' for k, (q, w) in enumerate(items)) + f'</div></div>{note}', "WORDS FROM GUESTS")
    def route(s, ey, h, ld, stops, trav, name, note=""):
        X = [60, 207, 353, 500, 647, 793, 940]; Y = [40, 130] * 4
        d = f"M0,{70} C20,55 40,40 60,40 " + " ".join(f"C{(X[k]+X[k+1])/2:.0f},{Y[k]} {(X[k]+X[k+1])/2:.0f},{Y[k+1]} {X[k+1]},{Y[k+1]}" for k in range(6)) + " C960,40 980,55 1000,70"
        o = cds = ""
        for k, (ic, t, w, p, alt) in enumerate(stops):
            y = 350 + Y[k]; up = k % 2 == 0
            o += f'<button class="pn" type="button" data-x="{X[k]}" style="left:{X[k]/10}%;top:{y}px" aria-label="{w}: {t}">{I[ic]}</button><span class="nm" style="left:{X[k]/10}%;' + (f'top:{y-84}px' if up else f'top:{y+40}px') + f'">{t}<small>{w}</small></span>'
            cds += f'<div class="cd">{s.img(f"r{k+1}", alt)}<div class="t"><small>{w}</small><b>{t}</b><p>{p}</p></div></div>'
        s.sec("route", f'<div class="wrap">{s.head(ey, h, ld)}<div class="rt rv"><svg class="p" viewBox="0 0 1000 170" preserveAspectRatio="none" aria-hidden="true"><path class="b" d="{d}"/><path class="g" d="{d}"/></svg>{o}<span class="tv" aria-hidden="true">{trav}</span>{cds}</div></div>{note}', name, id="route")
    def form(s, h, ld, people, opts=None, send="Send my enquiry", ey="Begin here", extra=""):
        s.hid += 1; s.cur = f"h{s.hid}"; p = s.slug[:2]
        sel = f'<div class="fld"><label for="{p}-opt">{opts[0]}</label><select id="{p}-opt" name="option">{"".join(f"<option>{x}</option>" for x in opts[1])}</select></div>' if opts else ''
        ppl = "".join(f'<br><b>{n}</b> · <a href="tel:{t.replace(" ", "").replace("(0)", "")}">{t}</a> · <a href="mailto:{e}">{e}</a>' for n, t, e in people)
        s.sec("form", f'''<div class="wrap">{s.head(ey, h, ld)}<div class="ef"><div class="fm rv"><form class="js-form" novalidate aria-labelledby="{s.cur}">
      <div class="frow2"><div class="fld"><label for="{p}-n">Your name</label><input id="{p}-n" name="name" autocomplete="name" required></div><div class="fld"><label for="{p}-e">Email address</label><input id="{p}-e" name="email" type="email" autocomplete="email" required></div></div>
      <div class="frow2"><div class="fld"><label for="{p}-t">Phone or WhatsApp</label><input id="{p}-t" name="phone" type="tel" autocomplete="tel" placeholder="Include your country code" required></div>{sel}</div>
      <div class="fld"><label for="{p}-m">Tell us a little about what you’re looking for</label><textarea id="{p}-m" name="note"></textarea></div>{extra}
      <div class="act"><button class="btn btn-o" type="submit">{send}</button><span>No commitment, just a conversation.</span></div>
      <p class="priv2">By sending this, you agree we may contact you about your enquiry. <a href="#">Privacy policy</a></p>
      <p class="wt">Prefer to talk first?{ppl}</p>
      <div class="sent" role="status"><b>Thank you. Your words have reached us.</b><span>Someone from our team will be in touch personally.</span></div>
    </form></div><div class="im rv d1">{s.img("form", s.d["formalt"], "abs")}</div></div></div>''', "ENQUIRY FORM", id="enquire")
    def faq(s, h, items, ld="", btn=""):
        s.sec("faq", f'<div class="narrow">{s.head("Questions", h, ld)}<div class="acc rv">' + "".join(f'<details{" open" if k == 0 else ""}><summary>{q}<i>{I["chev"]}</i></summary><p>{a}</p></details>' for k, (q, a) in enumerate(items)) + '</div>' + (f'<div class="mid"><a class="btn" href="#enquire">{btn}</a></div>' if btn else '') + '</div>', "FAQS", id="faq")
    def upcoming(s, h, four, ALL, ld=""):
        o = "".join(f'<a class="rv d{k}" href="{x}.html"><span class="im">{s.img("shared/" + ALL[x]["im"], ALL[x]["name"])}<span>{ALL[x]["when"]}</span></span><h3>{ALL[x]["name"]}</h3><p>{ALL[x]["line"]}</p><em>View retreat</em></a>' for k, x in enumerate(four))
        s.sec("upcoming", f'<div class="wrap">{s.head("Other journeys", h, ld)}<div class="oj">{o}</div><div class="mid"><a class="btn btn-fill" href="calendar.html">View all retreats</a></div></div>', "UPCOMING RETREATS")
    def raw(s, kind, body, name, **k): s.sec(kind, body, name, **k)

    # ---- assemble with a wave wherever the background changes
    def render(s, desc):
        secs, prev = s.out, None
        for x in secs:
            k = x["kind"]
            x["bg"] = None if k in ("hero", "photo") else "sand" if k == "tint" else next((c for c in PREF[k] if c != prev), PREF[k][0])
            prev = x["bg"]
        o = []
        for n, x in enumerate(secs):
            k, bg = x["kind"], x["bg"]; nx = secs[n+1]["bg"] if n + 1 < len(secs) else None; pv = secs[n-1]["bg"] if n else None
            top = wave(pv, n) if pv and pv != bg else ''
            bot = wave(nx, n, True, 78 if k == "hero" else 52) if bg is None and nx else ''
            lab = f' aria-label="{x["label"]}"' if x["label"] else ''
            if not lab and k != "hero":
                import re; m = re.search(r'id="(h\d+)"', x["body"]); lab = f' aria-labelledby="{m[1]}"' if m else ''
            cls = {"hero": "rh", "photo": "qb", "tint": "qb tint"}.get(k) or f'sc c-{bg} {x["cls"]}'.strip()
            idd = f' id="{x["id"]}"' if x["id"] else ' id="top"' if k == "hero" else ''
            o.append(f'<!-- ================= {n+1} {x["name"]} ================= -->\n<section class="{cls}"{idd}{lab}>{top}{x["body"]}{bot}</section>')
        last = COL[secs[-1]["bg"]]
        return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{s.d["name"]} | Retreats in the Wild</title>
<meta name="description" content="{_h.escape(desc, quote=True)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto+Serif:ital,opsz,wdth,wght@0,8..144,50..150,200..500;1,8..144,50..150,200..500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/ritw.css">
<link rel="stylesheet" href="css/ritw-shell.css">
<link rel="stylesheet" href="css/retreat.css">
<style>body{{--rs-foot-bg:{last}}}</style>
</head>
<!-- Generated by tools/build_retreats.py: edit the content there, not here. -->
<body data-page="calendar">
<div data-ritw="header"></div>
<main id="main">

{chr(10).join(o)}

</main>
<div data-ritw="footer"></div>
<script src="js/ritw-shell.js"></script>
<script src="js/site.js"></script>
<script src="js/retreat.js"></script>
</body>
</html>
'''

WORD = ["one", "two", "three", "four", "five", "six", "seven", "eight"]
MAP = '<div class="map" aria-hidden="true"><svg viewBox="0 0 160 108"><rect width="160" height="108" fill="#E9E3D4"/><path d="M0 34h160M0 78h160M42 0v108M112 0v108" stroke="#fff" stroke-width="3"/><path d="M-4 70c30-22 48 10 76-6s40-34 92-22" fill="none" stroke="#9DB8C4" stroke-width="9"/><path d="M84 30c-8 0-13 6-13 13 0 9 13 21 13 21s13-12 13-21c0-7-5-13-13-13Z" fill="#2D353A"/><circle cx="84" cy="43" r="4.5" fill="#FA942F"/></svg>NAME</div>'
