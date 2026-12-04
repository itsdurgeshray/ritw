/* =====================================================================
   Retreats in the Wild · site shell
   Renders the RITW header and footer (per the RITW References document):
     <div data-ritw="header"></div>
     <div data-ritw="footer"></div>                      RITW footer
     <div data-ritw="footer" data-newsletter></div>      newsletter band + footer
     <div data-ritw="footer" data-variant="mini"></div>  lead-gen footer
   <body data-page="…">  marks the current page in the navigation.
   <body class="head-solid"> gives pages without a photo hero a slate header.
   ?figma locks the layout at 1440px for design captures.
   ===================================================================== */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const page = document.body.dataset.page || "";

/* ?figma: lock the layout at 1440px whatever the window size */
if (new URLSearchParams(location.search).has("figma")) {
  const W = 1440;
  document.querySelector('meta[name="viewport"]')?.setAttribute("content", "width=" + W);
  document.documentElement.classList.add("figma-lock");
  const st = document.createElement("style");
  st.textContent = `html.figma-lock{min-width:${W}px;overflow-x:auto}html.figma-lock body{width:${W}px;min-width:${W}px;margin:0}html.figma-lock .rs-head{width:${W}px;right:auto}`;
  document.head.appendChild(st);
  const at = t => t.split(",").some(q => { const mx = q.match(/max-width:\s*(\d+)/), mn = q.match(/min-width:\s*(\d+)/); return (!mx || W <= +mx[1]) && (!mn || W >= +mn[1]); });
  const lock = rules => [...rules].forEach(r => { if (r instanceof CSSMediaRule) { const t = r.media.mediaText; if (/width/.test(t)) r.media.mediaText = at(t) ? "all" : "not all"; lock(r.cssRules); } });
  const run = () => [...document.styleSheets].forEach(s => { try { lock(s.cssRules); } catch (e) {} });
  run(); addEventListener("load", run);
}

const NAV = [
  ["Retreats", "calendar.html", "calendar"],
  ["About", "about.html", "about"],
  ["Philosophy", "philosophy.html", "philosophy"],
  ["Facilitators", "facilitators.html", "facilitators"],
  ["Inside the Retreats", "inside-the-retreats.html", "inside"],
  ["Journal", "journal.html", "journal"]
];
const FOOT = {
  "Retreats": [["Retreats for Women", "calendar.html#wild-woman"], ["Retreats for Men", "calendar.html#untamed-men"], ["Transformational Retreats", "calendar.html#all-h"], ["Pilgrimages", "calendar.html#india-pilgrimage"], ["Retreats at Nambwa", "calendar.html#upcoming"], ["Retreats in South Africa", "calendar.html#durban"], ["International Retreats", "calendar.html#all-h"], ["Retreats Calendar", "calendar.html"]],
  "The Experience": [["Inside the Retreats", "inside-the-retreats.html"], ["Guest Stories", "testimonials.html"], ["Stories from the Wild", "journal.html"]],
  "About Us": [["Our Philosophy", "philosophy.html"], ["Our Facilitators", "facilitators.html"], ["The Sijwa Project", "inside-the-retreats.html#sijwa-h"], ["Our Story", "about.html"], ["Contact", "contact.html"]]
};
const cur = id => id && id === page ? ' aria-current="page"' : "";
const logo = (href = "index.html") => `<a class="rs-logo" href="${href}" aria-label="Retreats in the Wild, home"><img src="img/butterfly-mark.png" alt="" width="82" height="67"><span class="lt"><b>Retreats</b><small>in the Wild</small></span></a>`;
const ico = {
  menu: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 7h18M3 12h18M3 17h18"/></svg>',
  x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 6l12 12M18 6 6 18"/></svg>',
  ig: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg>',
  fb: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.6V21h3Z"/></svg>',
  yt: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4a2.5 2.5 0 0 0-1.8 1.8C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8c1.6.4 7.8.4 7.8.4s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8ZM10 15V9l5.2 3L10 15Z"/></svg>',
  li: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.9 8.8H3.6V20h3.3V8.8ZM5.2 3.5a1.9 1.9 0 1 0 0 3.8 1.9 1.9 0 0 0 0-3.8ZM20.4 13.6c0-3-1.6-5-4.3-5-1.5 0-2.5.8-2.9 1.6V8.8H10V20h3.3v-5.6c0-1.5.3-2.9 2.1-2.9s1.8 1.7 1.8 3V20h3.3v-6.4Z"/></svg>',
  wa: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 20l1.2-3.6A8 8 0 1 1 8 19.1L4 20Z"/><path d="M9.2 8.6c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .5.4l.6 1.4c.1.2 0 .4-.1.6l-.4.5c-.1.1-.2.3 0 .5.4.7 1 1.3 1.7 1.7.2.1.4.1.5 0l.5-.5c.2-.2.4-.2.6-.1l1.4.6c.3.1.4.3.4.5v.5c0 .3-.1.6-.5.8-.6.3-1.5.4-2.6-.1a8 8 0 0 1-3.6-3.6c-.5-1.1-.4-2 .1-2.6"/></svg>'
};
/* [CONFIRM] Retreats in the Wild social profiles, email address and policy pages: links are placeholders */
const SOCIAL = `<a href="#" aria-label="Instagram">${ico.ig}</a><a href="#" aria-label="Facebook">${ico.fb}</a><a href="#" aria-label="YouTube">${ico.yt}</a><a href="#" aria-label="LinkedIn">${ico.li}</a><a href="https://wa.me/264811252122" aria-label="WhatsApp">${ico.wa}</a>`;
window.RITW_SOCIAL = SOCIAL;

const header = () => `<a class="skip" href="#main">Skip to content</a>
<header class="rs-head" id="rs-head">
  <div class="row">
    ${logo()}
    <ul class="rs-nav">${NAV.map(([t, h, id]) => `<li><a href="${h}"${cur(id)}>${t}</a></li>`).join("")}</ul>
    <a class="rs-cta" href="contact.html">Enquire</a>
    <button class="rs-burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="rs-drawer">${ico.menu}</button>
  </div>
</header>
<div class="rs-drawer" id="rs-drawer" aria-hidden="true">
  <div class="top">${logo()}<button class="x" type="button" aria-label="Close menu">${ico.x}</button></div>
  <nav aria-label="Mobile">${[...NAV, ["Guest Stories", "testimonials.html", "testimonials"], ["Contact", "contact.html", "contact"]].map(([t, h, id]) => `<a href="${h}"${cur(id)}>${t}</a>`).join("")}</nav>
  <a class="rs-cta" href="contact.html">Enquire</a>
</div>`;

/* ad landing pages: logo, phone and one call to action, no menu */
const lpHeader = (cta = "#enquire", label = "Begin here") => `<a class="skip" href="#main">Skip to content</a>
<header class="rs-head rs-lp" id="rs-head">
  <div class="row">
    ${logo("#top")}
    <div class="r"><a class="rs-tel" href="https://wa.me/264811252122">${ico.wa}<span>+264 (0)81 125 2122</span></a><a class="rs-cta" href="${cta}">${label}</a></div>
  </div>
</header>`;

/* landscape silhouette over the footer (hills, acacias and a lone elephant) */
const LAND = `<svg viewBox="0 0 1440 140" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 140V96c60-6 120-22 190-22s120 18 190 14 110-30 180-30 120 26 200 24 140-34 220-34 120 22 190 24 110-16 160-18 80 8 110 10v76Z"/><g fill="currentColor"><path d="M236 84c-2-14-4-26-2-34h4c2 8 0 20-2 34Z"/><path d="M206 52c10-8 30-12 30-12s22 2 34 10c-14 4-50 6-64 2Z"/><path d="M1096 78c-1-12-3-22-1-30h4c1 8 0 18-1 30Z"/><path d="M1072 50c9-7 27-10 27-10s20 2 31 9c-12 3-45 5-58 1Z"/><path d="M1162 82c-1-9-2-16 0-22h3c1 6 0 13-1 22Z"/><path d="M1146 62c6-5 18-7 18-7s14 1 21 6c-8 2-30 3-39 1Z"/><path d="M742 66c0-6 4-12 12-14 6-6 16-8 26-6 10-2 18 2 22 8 4 2 6 6 6 10v10h-4v-6h-4v8h-5v-8h-24v8h-5v-8h-4c-2 4-6 8-10 8 2-4 3-8 3-12-6 0-12 4-13 10Z"/></g></svg>`;

const newsletter = () => `<section class="rs-news" aria-labelledby="rs-news-h"><div class="in">
  <h2 id="rs-news-h">Stay Close to the Wild</h2>
  <p>New retreat dates, stories from the circle and the occasional letter from Nambwa.</p>
  <form class="rs-news-form" novalidate><label class="sr" for="rs-news-e">Email</label><input id="rs-news-e" type="email" placeholder="Your email address" autocomplete="email" required><button type="submit">Subscribe</button></form>
  <p class="ok">Thank you. You’re in the circle.</p>
  <p class="fine">We respect your inbox. Unsubscribe in one click.</p>
</div></section>`;

const footer = nl => `${nl ? newsletter() : ""}
<div class="rs-land" style="--rs-foot-top:${nl ? "#F7F4EC" : "var(--rs-foot-bg,#fff)"}">${LAND}</div>
<footer class="rs-foot">
  <span class="fly" aria-hidden="true"></span>
  <div class="in">
    <div class="grid">
      <div class="brand">${logo()}<p>Small, facilitator-led journeys in the world’s most meaningful wild places, from our lodge in Bwabwata National Park, Namibia.</p></div>
      ${Object.entries(FOOT).map(([t, items]) => `<div><h4>${t}</h4><ul>${items.map(([a, h]) => `<li><a href="${h}">${a}</a></li>`).join("")}</ul></div>`).join("")}
      <div><h4>Contact</h4><ul><li><a href="tel:+264811252122">+264 (0)81 125 2122</a></li><li><a href="mailto:hello@retreatsinthewild.com">hello@retreatsinthewild.com</a></li><li><address>Bougain Villas Mall, Unit 21, Sam Nujoma Avenue, Klein Windhoek, Namibia</address></li></ul><div class="rs-soc">${SOCIAL}</div></div>
    </div>
    <div class="base">
      <div class="l"><span>© 2026 Retreats in the Wild</span><a href="#">Website policies</a><a href="#">Booking terms</a></div>
      <!-- Accreditation marks: UNESCO, ATTA, Carbonscored [CONFIRM current] -->
      <div class="marks"><a href="https://www.unesco.org/en/sustainable-development"><img src="img/unesco.jpg" alt="UNESCO Sustainable Travel Pledge" width="90" height="50" loading="lazy"></a><a href="https://awards.atta.travel/winners-finalists-2024/"><img src="img/atta.jpg" alt="ATTA Awards 2024 Winner" width="59" height="50" loading="lazy"></a><a href="https://carbonscored.com/"><img src="img/carbonscored.jpg" alt="Carbonscored" width="74" height="50" loading="lazy"></a></div>
    </div>
  </div>
</footer>`;
const mini = () => `<footer class="rs-mini"><div class="in"><span>© 2026 Retreats in the Wild</span><span class="l"><a href="tel:+264811252122">+264 (0)81 125 2122</a><a href="mailto:hello@retreatsinthewild.com">hello@retreatsinthewild.com</a><a href="#">Privacy policy</a><a href="#">Booking terms</a></span></div></footer>`;

$$('[data-ritw="header"]').forEach(el => el.outerHTML = el.dataset.variant === "lp" ? lpHeader(el.dataset.cta, el.dataset.label) : header());
$$('[data-ritw="footer"]').forEach(el => el.outerHTML = el.dataset.variant === "mini" ? mini() : footer(el.hasAttribute("data-newsletter")));

const head = $("#rs-head");
if (head) {
  const onScroll = () => head.classList.toggle("solid", scrollY > 40);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  const drawer = $("#rs-drawer"), burger = $(".rs-burger", head);
  if (drawer && burger) {
  const set = open => { drawer.classList.toggle("open", open); drawer.setAttribute("aria-hidden", !open); burger.setAttribute("aria-expanded", open); document.body.classList.toggle("menu-open", open); };
  burger.addEventListener("click", () => set(true));
  $(".x", drawer).addEventListener("click", () => set(false));
  $$("a", drawer).forEach(a => a.addEventListener("click", () => set(false)));
  addEventListener("keydown", e => { if (e.key === "Escape" && drawer.classList.contains("open")) set(false); });
  }
}
$$(".rs-news-form").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const i = $("input", f); if (!i.checkValidity()) { i.focus(); return; } f.classList.add("done"); }));
})();
