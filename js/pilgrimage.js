/* =====================================================================
   Retreats in the Wild · Pilgrimages landing page and Thank-you page
   Load after js/site.js (which runs the three-step form and validation).
     [data-pick="india"]  preselects that pilgrimage in the hero form
     ?step=2 | ?step=3    opens the enquiry forms on that step (for Figma captures)
     ?p=india|egypt|peru|more   chooses the Thank-you message
   ===================================================================== */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const q = new URLSearchParams(location.search);

/* "Explore the … Pilgrimage" buttons: choose it in the hero form, then go to the form */
$$("[data-pick]").forEach(b => b.addEventListener("click", () => {
  $$(`.pform input[name="pilgrimage"][value="${b.dataset.pick}"]`).forEach(r => { r.checked = true; });
}));

/* after a valid submit (site.js adds .done), go to the Thank-you page for that pilgrimage */
$$(".pform").forEach(f => f.addEventListener("submit", () => {
  if (!f.classList.contains("done")) return;
  const v = $('input[name="pilgrimage"]:checked', f)?.value || "more";
  location.href = "thank-you.html?p=" + (["india", "egypt", "peru"].includes(v) ? v : "more");
}));

/* ?step=2 or ?step=3: open every enquiry form on that step, for design captures */
const step = parseInt(q.get("step"), 10);
if (step >= 2 && step <= 3) $$(".pform").forEach(f => {
  const i = step - 1;
  $$(".fstep", f).forEach((s, k) => s.classList.toggle("on", k === i));
  $$(".prog i", f).forEach((b, k) => b.classList.toggle("on", k <= i));
  const no = $(".stepno", f); if (no) no.textContent = `Step ${step} of 3`;
  $("[data-back]", f).hidden = false;
  $("[data-next]", f).hidden = step === 3;
  $("[data-send]", f).hidden = step !== 3;
});

/* Thank-you page: show the message for the pilgrimage enquired about */
const p = q.get("p");
if (p && $(`.yours[data-p="${CSS.escape(p)}"]`)) $$(".yours[data-p]").forEach(el => el.classList.toggle("on", el.dataset.p === p));
})();
