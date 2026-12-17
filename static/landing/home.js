const navigation = document.querySelector("#navigation");
const menu = document.querySelector(".menu");
const selector = document.querySelector(".tabbar");
const dialog = document.querySelector("dialog");

function setMenu(open) {
  navigation.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", String(open));
  menu.textContent = open ? "×" : "☰";
}

menu.addEventListener("click", () =>
  setMenu(!navigation.classList.contains("open")),
);
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && navigation.classList.contains("open")) {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener("click", (event) => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.querySelectorAll("[data-mode]").forEach((control) => {
  control.addEventListener("click", () => {
    const mode = control.dataset.mode;
    selector.classList.toggle("alt", mode === "recorded");
    selector.querySelectorAll("button").forEach((button) => {
      const active = button.dataset.mode === mode;
      button.setAttribute("aria-pressed", String(active));
      document.getElementById(button.dataset.mode).hidden = !active;
    });
  });
});
document.querySelectorAll("[data-message]").forEach((button) => {
  button.addEventListener("click", () => {
    dialog.querySelector("h3").textContent = button.dataset.title;
    dialog.querySelector("p").textContent = button.dataset.message;
    dialog.showModal();
  });
});
