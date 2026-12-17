// jamers99.com: the photo viewer, the carousels, the photo guard and the dimming header photo. The site works without it.

// ---------- photo guard ----------
// No right-click menu or dragging on images, as on the old Adobe site. It only deters
// casual saving: the files are still public. The logo is left alone.
for (const type of ["contextmenu", "dragstart"]) {
  document.addEventListener(type, (e) => {
    if (e.target instanceof HTMLImageElement && !e.target.closest(".logo")) e.preventDefault();
  });
}

// ---------- lightbox ----------
// Any <figure data-full="..."> opens full size. Arrows, swipe and Esc move through
// the figures on the same page. Opening adds a history entry, so Back closes it.
(() => {
  const lb = document.querySelector(".lb");
  if (!lb) return;
  const img = lb.querySelector("img"), cap = lb.querySelector(".lb-cap"), num = lb.querySelector(".lb-n");
  let figs = [], i = 0, opener = null, inHistory = false;

  function show(n) {
    i = (n + figs.length) % figs.length;
    const f = figs[i];
    img.src = f.dataset.full;
    img.alt = f.querySelector("img")?.alt || "";
    cap.textContent = f.dataset.caption || "";
    num.textContent = figs.length > 1 ? `${i + 1} / ${figs.length}` : "";
    // Warm the next photo so arrowing through feels instant.
    const next = figs[(i + 1) % figs.length];
    if (next) new Image().src = next.dataset.full;
  }
  function open(f) {
    figs = [...document.querySelectorAll("figure[data-full]")];
    opener = f;
    show(figs.indexOf(f));
    lb.hidden = false;
    document.body.classList.add("lb-open");
    lb.querySelector(".lb-x").focus();
    history.pushState({ lb: true }, "");
    inHistory = true;
  }
  function close(fromBack) {
    if (lb.hidden) return;
    // Closed some other way: drop the entry open() added, so Back then leaves the page as usual.
    if (inHistory && !fromBack) history.back();
    inHistory = false;
    lb.hidden = true;
    img.removeAttribute("src");
    document.body.classList.remove("lb-open");
    opener?.querySelector("img")?.focus?.();
  }

  document.addEventListener("click", (e) => {
    if (!lb.hidden) {
      if (e.target.closest(".lb-p")) show(i - 1);
      else if (e.target.closest(".lb-nx")) show(i + 1);
      else if (e.target !== img) close();
      return;
    }
    const f = e.target.closest("figure[data-full]");
    if (f && !e.target.closest("a")) { e.preventDefault(); open(f); }
  });
  document.addEventListener("keydown", (e) => {
    if (lb.hidden) {
      const f = e.target.closest?.("figure[data-full]");
      if (f && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); open(f); }
      return;
    }
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") show(i - 1);
    else if (e.key === "ArrowRight") show(i + 1);
    else if (e.key === "Tab") { e.preventDefault(); lb.querySelector(".lb-x").focus(); }
  });
  addEventListener("popstate", () => close(true));
  let x0 = null;
  lb.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) show(dx < 0 ? i + 1 : i - 1);
    x0 = null;
  });
  // Make photos reachable from the keyboard.
  document.querySelectorAll("figure[data-full]").forEach((f) => { f.tabIndex = 0; f.setAttribute("role", "button"); });
})();

// ---------- carousel ----------
document.querySelectorAll(".car").forEach((car) => {
  const btns = car.closest("section")?.querySelectorAll(".cb") || [];
  const update = () => {
    const max = car.scrollWidth - car.clientWidth;
    btns.forEach((b) => {
      b.hidden = max < 4;
      b.disabled = b.dataset.d < 0 ? car.scrollLeft < 4 : car.scrollLeft > max - 4;
    });
  };
  btns.forEach((b) => b.addEventListener("click", () => car.scrollBy({ left: b.dataset.d * car.clientWidth * 0.75 })));
  car.addEventListener("scroll", update, { passive: true });
  new ResizeObserver(update).observe(car);
});

// ---------- header photo ----------
// The photo stays behind the whole page; it dims to the page's ground as you scroll, quicker on the
// shorter region headers, and never quite all the way, so it's still faintly there behind the page.
(() => {
  const hero = document.querySelector(".hero");
  if (!hero) return;
  const reach = hero.classList.contains("short") ? 0.45 : 0.75;
  let queued = false;
  const dim = () => {
    queued = false;
    document.body.style.setProperty("--dim", Math.min(0.86, scrollY / (innerHeight * reach)).toFixed(3));
  };
  addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(dim); } }, { passive: true });
  dim();
})();
