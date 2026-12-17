/* =====================================================================
   Retreats in the Wild · retreat pages (load after js/site.js)
     .vt      vertical tabs             ?tab=3 opens the third (Figma)
     .iv      price region tabs         ?rate=2 opens the second
     .rc      photo card: click to raise the text over two thirds of it
     .mq      inclusions, drifting right to left (pauses on hover)
     .xp      expanding photo panels
     .rt .ar  route or sun arc with a traveller that moves on scroll
   ===================================================================== */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const q = new URLSearchParams(location.search), figma = q.has("figma");
const still = figma || matchMedia("(prefers-reduced-motion: reduce)").matches;

const tabs = (root, list, panels, start) => {
  const show = (i, focus) => {
    list.forEach((t, k) => { t.setAttribute("aria-selected", k === i); t.tabIndex = k === i ? 0 : -1; });
    panels.forEach((p, k) => p.classList.toggle("on", k === i));
    if (focus) list[i].focus();
  };
  list.forEach((t, k) => {
    t.addEventListener("click", () => show(k));
    t.addEventListener("keydown", e => {
      const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); show((k + d + list.length) % list.length, true); }
    });
  });
  $$("[data-go]", root).forEach(b => b.addEventListener("click", () => show(+b.dataset.go, true)));
  show(Math.min(list.length - 1, Math.max(0, (start | 0) - 1)));
};
$$(".vt").forEach(v => tabs(v, $$("[role=tab]", v), $$(".vp", v), q.get("tab")));
$$(".iv").forEach(v => { const l = $$(".tabs [role=tab]", v); if (l.length) tabs(v, l, $$(".set", v), q.get("rate")); });

/* inclusions: repeat the cards once so the drift never shows a gap */
$$(".mq").forEach(m => {
  if (still) return;
  const tr = $(".tr", m), own = [...tr.children];
  own.forEach(c => { const k = c.cloneNode(true); k.tabIndex = -1; k.setAttribute("aria-hidden", "true"); tr.append(k); });
  const size = () => tr.style.setProperty("--mq", own[0].offsetLeft - tr.children[own.length].offsetLeft + "px");
  size(); addEventListener("resize", size);
});
$$(".rc").forEach(c => c.addEventListener("click", () => {
  const open = c.getAttribute("aria-expanded") === "true", group = c.parentElement;
  $$(".rc", group).forEach(x => x.setAttribute("aria-expanded", "false"));
  c.setAttribute("aria-expanded", !open);
  c.closest(".mq")?.classList.toggle("held", !open);
}));

$$(".xp").forEach(x => {
  const b = $$("button", x), set = i => b.forEach((e, k) => { e.classList.toggle("on", k === i); e.setAttribute("aria-expanded", k === i); });
  b.forEach((e, k) => { e.addEventListener("click", () => set(k)); e.addEventListener("pointerenter", p => p.pointerType === "mouse" && innerWidth > 820 && set(k)); });
  set(0);
});

/* a traveller on a path; pins carry data-x in path units (0 to 1000) */
$$(".rt,.ar").forEach(R => {
  const svg = $("svg.p", R), tv = $(".tv", R), pins = $$(".pn", R), cards = $$(".cd", R), P = window.RITW_PATH(svg, $(".b", svg), $(".g", svg));
  const pick = i => {
    pins.forEach((p, k) => p.classList.toggle("sel", k === i && cards.length > 0));
    cards.forEach((c, k) => {
      c.classList.toggle("on", k === i);
      if (k === i && innerWidth > 980) { const w = c.offsetWidth, x = pins[k].offsetLeft + 28; c.style.left = Math.max(0, Math.min(R.clientWidth - w, x - w / 2)) + "px"; }
    });
  };
  let chosen = false, last = -1;
  const place = t => {
    const p = P.to(Math.max(0, Math.min(1, t))), top = parseFloat(getComputedStyle(svg).top) || 0;
    tv.style.transform = `translate(${p.x - tv.offsetWidth / 2}px,${top + p.y - tv.offsetHeight / 2}px)`;
    let at = 0; pins.forEach((n, k) => { const on = p.u >= +n.dataset.x - 4; n.classList.toggle("on", on); if (on) at = k; });
    if (!chosen && at !== last) { last = at; pick(at); }
  };
  pins.forEach((p, k) => { const go = () => { chosen = true; pick(k); }; p.addEventListener("click", go); p.addEventListener("mouseenter", go); p.addEventListener("focus", go); });
  R.addEventListener("mouseleave", () => { chosen = false; });
  if (still) { place(figma ? .24 : 1); return; }
  const tick = () => { const r = R.getBoundingClientRect(), h = innerHeight; place((h * .72 - r.top) / (r.height + h * .12)); };
  addEventListener("scroll", tick, { passive: true }); addEventListener("resize", () => { P.size(); tick(); }); tick();
});

/* muted retreat film: plays on screen, with a pause button */
$$(".pcard2 video").forEach(v => {
  const b = v.parentElement.querySelector(".pp"), icon = () => { b.innerHTML = v.paused ? '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>' : '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>'; b.setAttribute("aria-label", v.paused ? "Play the film" : "Pause the film"); };
  let stopped = still; v.muted = true; icon();
  v.addEventListener("play", icon); v.addEventListener("pause", icon);
  b.addEventListener("click", () => { stopped = !v.paused; v.paused ? v.play() : v.pause(); });
  if (!still) new IntersectionObserver(([e]) => e.isIntersecting && !stopped ? v.play().catch(() => {}) : v.pause(), { threshold: .3 }).observe(v);
});
})();
