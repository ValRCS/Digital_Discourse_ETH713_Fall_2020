"use strict";
/* Shared, opt-in navigation. All links are static HTML fragment links. */
function fragmentId(hash) {
  if (!hash || hash[0] !== "#") return "";
  try { return decodeURIComponent(hash.slice(1)); } catch { return ""; }
}

function chooseActive(core, optional, line, atBottom = false) {
  if (!core.length) return null;
  let active = core[0];
  for (const entry of core) {
    if (entry.top <= line && (active.top > line || entry.top >= active.top)) active = entry;
  }
  if (atBottom) active = core[core.length - 1];
  // An expanded deep dive wins only while the reading line is inside it.
  if (!atBottom) {
    const nested = optional.filter(entry => entry.open && entry.top <= line && entry.bottom > line && entry.top >= active.top);
    if (nested.length) active = nested.reduce((a,b) => b.top >= a.top ? b : a);
  }
  return active.id;
}

function revealDetails(target) {
  let changed = false;
  for (let node = target; node; node = node.parentElement) {
    if (node.tagName === "DETAILS" && !node.open) {
      node.open = true;
      changed = true;
    }
  }
  return changed;
}

function mountLessonSidebar(doc = document, win = window) {
  const sidebar = doc.querySelector("[data-lesson-sidebar]");
  const content = doc.querySelector("[data-lesson-content]");
  if (!sidebar || !content) return null;
  const panel = sidebar.querySelector("[data-lesson-panel]");
  if (!panel) return null;
  const links = [...sidebar.querySelectorAll("a[data-lesson-target]")];
  const entries = links.map(link => ({
    id: fragmentId(link.getAttribute("href")),
    kind: link.getAttribute("data-lesson-target"),
    link
  })).map(entry => ({...entry, target: doc.getElementById(entry.id)}))
    .filter(entry => entry.target && content.contains(entry.target));
  if (!entries.length) return null;
  const byId = new Map(entries.map(entry => [entry.id, entry]));
  const media = win.matchMedia("(min-width: 1050px)");
  const frame = win.requestAnimationFrame.bind(win);
  let current = null, pending = false;
  function setActive(id, openGroup = false) {
    const entry = byId.get(id);
    if (!entry) return;
    if (openGroup) {
      const group = entry.link.closest(".lesson-sidebar-group");
      if (group) group.open = true;
    }
    if (current === id) return;
    current = id;
    for (const item of entries) {
      if (item.id === id) item.link.setAttribute("aria-current", "location");
      else item.link.removeAttribute("aria-current");
    }
    // Do not scroll the page or steal focus to reveal a sidebar link.
    if (media.matches && !sidebar.contains(doc.activeElement) && entry.link.getClientRects().length) {
      const r = entry.link.getBoundingClientRect(), s = sidebar.getBoundingClientRect();
      if (r.top < s.top + 8) sidebar.scrollTop += r.top - s.top - 8;
      else if (r.bottom > s.bottom - 8) sidebar.scrollTop += r.bottom - s.bottom + 8;
    }
  }
  function update() {
    pending = false;
    const positions = entries.map(({id,kind,target}) => {
      const rect = target.getBoundingClientRect();
      return {id,kind,top:rect.top,bottom:rect.bottom,open:target.tagName !== "DETAILS" || target.open};
    });
    const core = positions.filter(x => x.kind === "core").sort((a,b) => a.top-b.top);
    const optional = positions.filter(x => x.kind === "optional");
    const line = Math.min(140, Math.max(48, win.innerHeight * .18));
    const root = doc.documentElement;
    const atBottom = root.scrollHeight > win.innerHeight && root.scrollHeight - (win.scrollY + win.innerHeight) <= 2;
    const id = chooseActive(core, optional, line, atBottom);
    if (id) setActive(id, false);
  }
  function schedule() {
    if (!pending) {
      pending = true;
      frame(update);
    }
  }
  function adapt() {
    panel.open = media.matches;
    schedule();
  }
  function navigateHash(forceScroll = false) {
    const id = fragmentId(win.location.hash);
    const target = doc.getElementById(id);
    if (!target) { schedule(); return; }
    if (target === sidebar) {
      panel.open = true;
      if (forceScroll) frame(() => sidebar.scrollIntoView({block:"start"}));
      return;
    }
    if (!content.contains(target)) return;
    const changed = revealDetails(target);
    const entry = byId.get(id);
    if (entry) setActive(id, true);
    if (forceScroll || changed) frame(() => target.scrollIntoView({block:"start"}));
    schedule();
  }
  function onClick(event) {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest("a[href^='#']");
    if (!link || (!sidebar.contains(link) && !content.contains(link))) return;
    const id = fragmentId(link.getAttribute("href"));
    const target = doc.getElementById(id);
    if (!target) return;
    if (target === sidebar) {
      panel.open = true;
      return; // Native fragment navigation and history.
    }
    if (!content.contains(target)) return;
    revealDetails(target);
    if (byId.has(id)) setActive(id, true);
    if (sidebar.contains(link) && !media.matches) {
      panel.open = false;
      // Focus the destination after the default anchor jump, not the now-hidden link.
      frame(() => {
        const focusTarget = target.tagName === "DETAILS" ? target.querySelector("summary") || target : target;
        if (!focusTarget.hasAttribute("tabindex") && focusTarget.tagName !== "SUMMARY") focusTarget.setAttribute("tabindex", "-1");
        focusTarget.focus({preventScroll:true});
      });
    }
    schedule();
  }
  adapt();
  doc.addEventListener("click", onClick);
  win.addEventListener("hashchange", () => navigateHash());
  win.addEventListener("scroll", schedule, {passive:true});
  win.addEventListener("resize", schedule, {passive:true});
  content.addEventListener("toggle", schedule, true);
  panel.addEventListener("toggle", schedule);
  if (media.addEventListener) media.addEventListener("change", adapt);
  else if (media.addListener) media.addListener(adapt);
  // Observer handles section visibility changes caused by expanding content;
  // the rAF-coalesced scroll path handles very tall sections and older browsers.
  if (typeof win.IntersectionObserver === "function") {
    const observer = new win.IntersectionObserver(schedule, {rootMargin:"0px 0px -65% 0px",threshold:0});
    for (const entry of entries) observer.observe(entry.target);
  }
  if (typeof win.ResizeObserver === "function") {
    const observer = new win.ResizeObserver(schedule);
    observer.observe(content);
  }
  navigateHash(Boolean(win.location.hash));
  schedule();
  return {update, navigateHash};
}
if (typeof module !== "undefined" && module.exports) module.exports = {fragmentId,chooseActive,revealDetails,mountLessonSidebar};
if (typeof document !== "undefined" && typeof window !== "undefined") mountLessonSidebar();
