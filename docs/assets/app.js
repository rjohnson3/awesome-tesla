(() => {
  "use strict";
  const form = document.querySelector("#filters");
  const query = document.querySelector("#search");
  const category = document.querySelector("#category");
  const platform = document.querySelector("#platform");
  const price = document.querySelector("#price");
  const access = document.querySelector("#access");
  const source = document.querySelector("#open-source");
  const reviewed = document.querySelector("#reviewed");
  const recent = document.querySelector("#recent");
  const cards = Array.from(document.querySelectorAll(".resource"));
  const groups = Array.from(document.querySelectorAll("[data-section]"));
  const count = document.querySelector("#result-count");
  const empty = document.querySelector("#empty");
  const latestAdded = cards.map(card => card.dataset.added).filter(Boolean).sort().at(-1);
  function filter() {
    const tokens = query.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const card of cards) {
      const d = card.dataset;
      const matches = tokens.every(t => d.search.toLowerCase().includes(t)) &&
        (!category.value || d.category === category.value) &&
        (!platform.value || d.platforms.split("|").includes(platform.value)) &&
        (!price.value || d.price === price.value) &&
        (!access.value || d.access === access.value) &&
        (!source.checked || d.source === "yes") &&
        (!reviewed.checked || d.review === "documentation-reviewed") &&
        (!recent.checked || (latestAdded && d.added === latestAdded));
      card.hidden = !matches;
      if (matches) total += 1;
    }
    for (const group of groups) {
      const n = group.querySelectorAll(".resource:not([hidden])").length;
      group.hidden = !n;
      group.querySelector(".category-count").textContent = n === 1 ? "1 resource" : n + " resources";
    }
    count.textContent = "Showing " + total + " of " + cards.length + " resources";
    empty.hidden = total !== 0;
  }
  function reset() { form.reset(); filter(); query.focus(); }
  form.addEventListener("submit", event => { event.preventDefault(); filter(); });
  form.addEventListener("input", filter);
  form.addEventListener("change", filter);
  document.querySelector("#reset-filters").addEventListener("click", reset);
  document.querySelector("#clear-empty").addEventListener("click", reset);
  filter();
})();
