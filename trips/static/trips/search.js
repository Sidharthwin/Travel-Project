// Shows that a search is running. The search works without this script.
const searchForms = document.querySelectorAll("[data-search-form]");
const searchStatus = document.querySelector("[data-search-status]");

function setSearching(isSearching) {
  for (const form of searchForms) {
    form.querySelector("button").disabled = isSearching;
  }
  if (searchStatus) {
    searchStatus.textContent = isSearching ? "Searching…" : "";
  }
}

for (const form of searchForms) {
  form.addEventListener("submit", () => setSearching(true));
}

// The Back button can restore the page as it was left, still "Searching…".
window.addEventListener("pageshow", (event) => {
  if (event.persisted) {
    setSearching(false);
  }
});
