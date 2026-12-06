const clock = document.getElementById("clock");
const period = document.getElementById("period");
const dateText = document.getElementById("date");
const formatSelect = document.getElementById("clock-format");

function updateClock() {
  const now = new Date();
  let hours = now.getHours();
  const minutes = String(now.getMinutes()).padStart(2, "0");
  const seconds = String(now.getSeconds()).padStart(2, "0");
  const ampm = hours >= 12 ? "PM" : "AM";

  if (formatSelect.value === "12") {
    hours = hours % 12 || 12;
    period.textContent = ampm;
  } else {
    period.textContent = "";
  }

  clock.textContent =
    `${String(hours).padStart(2, "0")}:${minutes}:${seconds}`;

  dateText.textContent = now.toLocaleDateString("en-IN", {
    weekday: "long",
    day: "numeric",
    month: "long",
    year: "numeric"
  });
}

formatSelect.addEventListener("change", updateClock);
updateClock();
setInterval(updateClock, 1000);
