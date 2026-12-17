/* =====================================================================
   Retreats in the Wild · shared page interactions (inner pages)
   Load after js/ritw-shell.js, which renders the Retreats in the Wild
   header and footer.
   ===================================================================== */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const q = new URLSearchParams(location.search);
const figma = q.has("figma");
if (figma) document.body.classList.add("figma");

const X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 6l12 12M18 6 6 18"/></svg>';
/* social icons for facilitator profiles come from the site shell */
$$('[data-site="social"]').forEach(el => { el.classList.add("soc"); el.innerHTML ||= window.RITW_SOCIAL || ""; });
/* shared dialogs */
document.body.insertAdjacentHTML("beforeend", '<dialog class="lb" id="lb"><button class="x" type="button" aria-label="Close video">' + X + '</button><video controls playsinline></video></dialog>');

/* ---------- reveal ---------- */
if (!figma && "IntersectionObserver" in window) {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
  $$(".rv").forEach(el => io.observe(el));
} else $$(".rv").forEach(el => el.classList.add("in"));

/* ---------- video: lightbox [data-video] on buttons, inline [data-inline] ---------- */
const lb = $("#lb"), lbv = $("video", lb);
$$("[data-video]").forEach(b => b.addEventListener("click", () => {
  if (b.hasAttribute("data-inline")) {
    if ($("video", b)) return;
    const v = document.createElement("video");
    v.src = b.dataset.video; v.controls = true; v.playsInline = true; v.autoplay = true;
    b.appendChild(v); v.play().catch(() => {});
    return;
  }
  lbv.src = b.dataset.video; lb.showModal(); lbv.play().catch(() => {});
}));
$(".x", lb).addEventListener("click", () => lb.close());
lb.addEventListener("close", () => { lbv.pause(); lbv.removeAttribute("src"); lbv.load(); });
lb.addEventListener("click", e => { if (e.target === lb) lb.close(); });

/* ---------- popups: [data-open="#id"] ---------- */
$$("[data-open]").forEach(b => b.addEventListener("click", e => { const d = $(b.dataset.open); if (d) { e.preventDefault(); d.showModal(); } }));
$$("dialog.pop").forEach(d => {
  $(".x", d)?.addEventListener("click", () => d.close());
  d.addEventListener("click", e => { if (e.target === d) d.close(); });
});

/* ---------- forms: light client-side validation, success state (no backend in prototype) ---------- */
const validate = scope => {
  let ok = true;
  $$("input,select,textarea", scope).forEach(f => {
    if (f.type === "radio") return;
    const bad = !f.checkValidity();
    f.classList.toggle("bad", bad); if (bad && ok) { f.focus(); ok = false; }
  });
  $$(".opts", scope).forEach(g => {
    const req = $("input[required]", g); if (!req) return;
    const bad = !$("input:checked", g); g.classList.toggle("err", bad); if (bad) ok = false;
  });
  return ok;
};
$$("input,select,textarea").forEach(f => f.addEventListener("input", () => f.classList.remove("bad")));
$$("form.js-form").forEach(f => f.addEventListener("submit", e => {
  e.preventDefault(); if (!validate(f)) return;
  f.classList.add("done");
  f.closest("dialog")?.querySelector("h3")?.classList.add("hide");
}));
$$("form.js-news").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); if (validate(f)) f.classList.add("done"); }));

/* multi-step form: .msform > fieldset.fstep ; [data-next] [data-back] ; .prog i */
$$("form.msform").forEach(f => {
  const steps = $$(".fstep", f), bars = $$(".prog i", f), no = $(".stepno", f), back = $("[data-back]", f), next = $("[data-next]", f), sendBtn = $("[data-send]", f);
  let i = 0;
  const show = n => {
    i = n; steps.forEach((s, k) => s.classList.toggle("on", k === i)); bars.forEach((b, k) => b.classList.toggle("on", k <= i));
    if (no) no.textContent = `Step ${i + 1} of ${steps.length}`;
    back.hidden = i === 0; next.hidden = i === steps.length - 1; sendBtn.hidden = i !== steps.length - 1;
    f.dispatchEvent(new CustomEvent("step", { detail: i }));
  };
  next.addEventListener("click", () => { if (validate(steps[i])) { show(i + 1); f.scrollIntoView({ behavior: "smooth", block: "start" }); } });
  back.addEventListener("click", () => show(i - 1));
  f.addEventListener("submit", e => { e.preventDefault(); if (!validate(steps[i])) return; f.classList.add("done"); });
  show(0);
});

/* ?retreat=slug preselects any retreat field (select or radio) */
const pre = q.get("retreat");
if (pre) {
  $$('select[name="retreat"]').forEach(s => { const o = [...s.options].find(o => o.value === pre); if (o) s.value = pre; });
  $$(`input[name="retreat"][value="${CSS.escape(pre)}"]`).forEach(r => { r.checked = true; r.dispatchEvent(new Event("change", { bubbles: true })); });
}

/* ---------- loop carousel: autoplay 4.5s, pause on hover/focus/touch, arrows, dots, swipe ---------- */
$$(".loop").forEach(L => {
  const track = $(".track", L), dotsEl = $(".dots", L), prev = $("[data-prev]", L), nextB = $("[data-next]", L);
  const cards = [...track.children];
  const step = () => cards[1] ? cards[1].offsetLeft - cards[0].offsetLeft : track.clientWidth;
  const perView = () => Math.max(1, Math.round(track.clientWidth / step()));
  const pages = () => Math.max(1, cards.length - perView() + 1);
  const idx = () => Math.round(track.scrollLeft / step());
  const go = n => { const p = pages(); n = (n + p) % p; track.scrollTo({ left: n * step(), behavior: "smooth" }); };
  const drawDots = () => {
    if (!dotsEl) return;
    dotsEl.innerHTML = Array.from({ length: pages() }, (_, k) => `<button type="button" aria-label="Go to slide ${k + 1}"></button>`).join("");
    $$("button", dotsEl).forEach((b, k) => b.addEventListener("click", () => { go(k); hold(); }));
    sync();
  };
  const sync = () => dotsEl && $$("button", dotsEl).forEach((b, k) => b.setAttribute("aria-current", k === Math.min(idx(), pages() - 1)));
  let paused = false, timer, resume;
  const hold = () => { paused = true; clearTimeout(resume); resume = setTimeout(() => paused = false, 8000); };
  prev?.addEventListener("click", () => { go(idx() - 1); hold(); });
  nextB?.addEventListener("click", () => { go(idx() + 1); hold(); });
  L.addEventListener("mouseenter", () => paused = true); L.addEventListener("mouseleave", () => paused = false);
  L.addEventListener("focusin", () => paused = true); L.addEventListener("focusout", () => paused = false);
  track.addEventListener("touchstart", hold, { passive: true });
  track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
  addEventListener("resize", drawDots);
  drawDots();
  if (!figma && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const io = new IntersectionObserver(([e]) => { clearInterval(timer); if (e.isIntersecting) timer = setInterval(() => { if (!paused && !document.hidden) go(idx() + 1); }, +L.dataset.interval || 4500); });
    io.observe(L);
  }
});

/* ---------- marquee: duplicates children for a seamless auto scroll ---------- */
$$(".marquee .mq").forEach(m => { m.innerHTML += m.innerHTML; $$(":scope > *", m).slice(m.children.length / 2).forEach(c => c.setAttribute("aria-hidden", "true")); });

/* ---------- filter chips: .chips[data-for="#list"] buttons[data-f] ; items [data-tags] ---------- */
$$(".chips[data-for]").forEach(c => {
  const list = $(c.dataset.for), btns = $$("button", c), empty = $(c.dataset.empty || "#none");
  btns.forEach(b => b.addEventListener("click", () => {
    btns.forEach(x => x.setAttribute("aria-pressed", x === b));
    const f = b.dataset.f; let n = 0;
    $$("[data-tags]", list).forEach(it => { const show = f === "all" || it.dataset.tags.split(" ").includes(f); it.hidden = !show; if (show) n++; });
    empty?.classList.toggle("on", n === 0);
    list.dispatchEvent(new Event("filtered"));
  }));
});

/* ---------- timeline progress ---------- */
$$(".tline").forEach(t => {
  const io = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; t.style.setProperty("--p", "100%"); $$("li", t).forEach((li, k) => setTimeout(() => li.classList.add("on"), 300 + k * 380)); io.disconnect(); }, { threshold: .35 });
  figma ? (t.style.setProperty("--p", "100%"), $$("li", t).forEach(li => li.classList.add("on"))) : io.observe(t);
});

/* ---------- drawn paths at true size ----------
   Redraws a stretched SVG in real pixels (no preserveAspectRatio="none", no scaled strokes) and shows
   progress as a shorter path rather than a dash offset, so it imports as plain vectors. */
const realPath = (svg, base, prog) => {
  const vb = svg.viewBox.baseVal, W0 = vb.width, H0 = vb.height, d0 = base.getAttribute("d");
  let sx = 1, L = 0;
  const size = () => {
    const w = svg.clientWidth, h = svg.clientHeight; if (!w || !h) return;
    sx = w / W0; const sy = h / H0;
    const d = d0.replace(/(-?[\d.]+)[ ,]+(-?[\d.]+)/g, (m, x, y) => `${(x * sx).toFixed(1)} ${(y * sy).toFixed(1)}`);
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`); svg.removeAttribute("preserveAspectRatio"); base.setAttribute("d", d); L = base.getTotalLength();
  };
  size();
  return {
    size, get sx() { return sx; },
    to(t) {
      const n = Math.max(1, Math.ceil(L * t / 10)); let d = "";
      for (let k = 0; k <= n; k++) { const p = base.getPointAtLength(L * t * k / n); d += (k ? "L" : "M") + p.x.toFixed(1) + " " + p.y.toFixed(1); }
      prog.setAttribute("d", d); const p = base.getPointAtLength(L * t), q = base.getPointAtLength(Math.min(L, L * t + 4));
      return { x: p.x, y: p.y, u: p.x / sx, angle: Math.atan2(q.y - p.y, q.x - p.x) * 180 / Math.PI };
    }
  };
};
window.RITW_PATH = realPath;

/* ---------- wavy timeline: a butterfly travels the path as the section scrolls past ---------- */
$$("[data-road]").forEach(R => {
  const svg = $(".wave", R), fly = $(".flyer", R), lis = $$("li", R);
  if (!svg || !fly) return;
  const P = realPath(svg, $(".base", svg), $(".prog", svg)), stops = [100, 300, 500, 700, 900];
  const place = t => {
    const p = P.to(Math.max(0, Math.min(1, t)));
    fly.style.transform = `translate(${p.x - fly.offsetWidth / 2}px, ${(parseFloat(getComputedStyle(svg).top) || 0) + p.y - fly.offsetHeight / 2}px)`;
    lis.forEach((li, k) => li.classList.toggle("on", p.u >= stops[k] - 2));
  };
  if (figma || matchMedia("(prefers-reduced-motion: reduce)").matches) { place(1); return; }
  const tick = () => { const r = R.getBoundingClientRect(), vh = innerHeight; place((vh * .8 - r.top) / (r.height + vh * .3)); };
  addEventListener("scroll", tick, { passive: true }); addEventListener("resize", () => { P.size(); tick(); }); tick();
});

/* ---------- centre-focus carousel (.cflow): middle slide larger, neighbours peek in ----------
   .cflow > .stage > .slide*   optional .cap > [data-i]   optional .dots   .nav [data-prev]/[data-next]
   data-auto="5000" autoplays (paused on hover and focus); clicking a side slide brings it to the centre */
$$(".cflow").forEach(C => {
  const slides = $$(".slide", C), n = slides.length, dots = $(".dots", C), caps = $$(".cap [data-i]", C);
  let i = 0, timer, paused = false;
  const probe = document.createElement("span"); probe.style.cssText = "position:absolute;visibility:hidden;height:0;width:var(--cf-w,440px)"; C.append(probe);
  const W = () => probe.offsetWidth;
  const draw = () => {
    const w = W();
    slides.forEach((s, k) => {
      let d = k - i; if (d > n / 2) d -= n; if (d < -n / 2) d += n;
      const a = Math.abs(d);
      s.style.setProperty("--x", d * w * .74 + "px");
      s.style.setProperty("--s", a === 0 ? 1 : a === 1 ? .8 : .66);
      s.style.setProperty("--o", a === 0 ? 1 : a === 1 ? .75 : a === 2 ? .35 : 0);
      s.style.setProperty("--z", 10 - a);
      s.setAttribute("aria-hidden", a !== 0);
      s.tabIndex = a === 0 ? 0 : -1;
    });
    caps.forEach(c => c.hidden = +c.dataset.i !== i);
    dots && $$("button", dots).forEach((b, k) => b.setAttribute("aria-current", k === i));
  };
  const go = k => { i = (k + n) % n; draw(); };
  if (dots) { dots.innerHTML = slides.map((_, k) => `<button type="button" aria-label="Slide ${k + 1}"></button>`).join(""); $$("button", dots).forEach((b, k) => b.addEventListener("click", () => go(k))); }
  $("[data-prev]", C)?.addEventListener("click", () => go(i - 1));
  $("[data-next]", C)?.addEventListener("click", () => go(i + 1));
  slides.forEach((s, k) => s.addEventListener("click", e => { if (k !== i) { e.preventDefault(); go(k); } }));
  let x0 = null;
  $(".stage", C).addEventListener("pointerdown", e => x0 = e.clientX);
  $(".stage", C).addEventListener("pointerup", e => { if (x0 !== null && Math.abs(e.clientX - x0) > 40) go(i + (e.clientX < x0 ? 1 : -1)); x0 = null; });
  C.addEventListener("keydown", e => { if (e.key === "ArrowRight") go(i + 1); if (e.key === "ArrowLeft") go(i - 1); });
  C.addEventListener("mouseenter", () => paused = true); C.addEventListener("mouseleave", () => paused = false);
  C.addEventListener("focusin", () => paused = true); C.addEventListener("focusout", () => paused = false);
  if (C.dataset.auto && !figma && !matchMedia("(prefers-reduced-motion: reduce)").matches) timer = setInterval(() => { if (!paused && !document.hidden) go(i + 1); }, +C.dataset.auto);
  addEventListener("resize", draw);
  draw();
});

/* autoplaying muted videos only play while on screen */
$$("video[data-autoplay]").forEach(v => {
  v.muted = true; v.loop = true; v.playsInline = true;
  if (figma) return;
  new IntersectionObserver(([e]) => e.isIntersecting ? v.play().catch(() => {}) : v.pause(), { threshold: .25 }).observe(v);
});

window.RITW = { $, $$, q, figma };
})();
