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
// the figures on the same page. The open photo's file name is in the URL (#012), so a
// photo can be linked to. Opening adds a history entry, so Back closes it; moving between
// photos only rewrites that entry.
(() => {
  const lb = document.querySelector(".lb");
  if (!lb) return;
  const img = lb.querySelector("img"), cap = lb.querySelector(".lb-cap"), num = lb.querySelector(".lb-n");
  let figs = [], i = 0, opener = null, inHistory = false;

  const all = () => [...document.querySelectorAll("figure[data-full]")];
  const idOf = (f) => f.dataset.full.split("/").pop().replace(/\.\w+$/, "");
  const byHash = () => location.hash.length > 1 && all().find((f) => idOf(f) === location.hash.slice(1));
  const here = location.pathname + location.search;

  function show(n) {
    i = (n + figs.length) % figs.length;
    const f = figs[i];
    if (!lb.hidden) history.replaceState(history.state, "", "#" + idOf(f));
    load(img, f);
    img.alt = f.querySelector("img")?.alt || "";
    cap.textContent = f.dataset.caption || "";
    num.textContent = figs.length > 1 ? `${i + 1} / ${figs.length}` : "";
    // Warm the next photo so arrowing through feels instant.
    load(new Image(), figs[(i + 1) % figs.length]);
  }
  // The figure's own sizes, so a phone gets the 1200px copy rather than the 2000px one.
  function load(target, f) {
    target.sizes = "100vw";
    target.srcset = f.querySelector("img")?.srcset || "";
    target.src = f.dataset.full;
  }
  // how: "click" adds a history entry for the photo; "link" (the page was opened on a
  // photo's URL) first turns the current entry into the plain page, so Back lands on the
  // album; "forward" (Forward back onto a photo) reuses the entry that's already there.
  function open(f, how = "click") {
    figs = all();
    opener = f;
    show(figs.indexOf(f));
    lb.hidden = false;
    document.body.classList.add("lb-open");
    lb.querySelector(".lb-x").focus();
    if (how === "link") history.replaceState(null, "", here);
    if (how === "forward") history.replaceState({ lb: true }, "", "#" + idOf(f));
    else history.pushState({ lb: true }, "", "#" + idOf(f));
    inHistory = true;
  }
  function close(fromBack) {
    if (lb.hidden) return;
    // Closed some other way: drop the entry open() added, so Back then leaves the page as usual.
    if (inHistory && !fromBack) history.back();
    inHistory = false;
    lb.hidden = true;
    img.removeAttribute("srcset");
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
  addEventListener("popstate", () => {
    const f = byHash();
    if (f && lb.hidden) open(f, "forward");
    else if (!f) close(true);
  });
  let x0 = null;
  lb.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) show(dx < 0 ? i + 1 : i - 1);
    x0 = null;
  });
  // Make photos reachable from the keyboard.
  all().forEach((f) => { f.tabIndex = 0; f.setAttribute("role", "button"); });
  // Opened on a photo's link: show it.
  const linked = byHash();
  if (linked) open(linked, "link");
})();

// ---------- carousel ----------
document.querySelectorAll(".car").forEach((car) => {
  const btns = car.closest("section")?.querySelectorAll(".cb") || [];
  const update = () => {
    const max = car.scrollWidth - car.clientWidth, x = car.scrollLeft;
    btns.forEach((b) => {
      b.hidden = max < 4;
      b.disabled = b.dataset.d < 0 ? x < 4 : x > max - 4;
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
  let queued = false, last;
  const dim = () => {
    queued = false;
    const v = Math.min(0.86, scrollY / (innerHeight * reach)).toFixed(3);
    if (v !== last) hero.style.setProperty("--dim", (last = v));
  };
  addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(dim); } }, { passive: true });
  dim();
})();
