const units = [["year", 31536000], ["month", 2592000], ["day", 86400],
               ["hour", 3600], ["minute", 60], ["second", 1]];

document.querySelector("#random").addEventListener("click", event => {
  const patterns = document.querySelectorAll("#patterns a");
  if (!patterns.length || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  location.href = patterns[Math.floor(Math.random() * patterns.length)].href;
});

const now = Date.now();
for (const time of document.querySelectorAll("time")) {
  const stamp = new Date(time.dateTime);
  const age = (now - stamp) / 1000;
  if (!Number.isFinite(age) || age < 0) continue;
  if (stamp.toISOString() !== time.dateTime.replace(/Z$/, ".000Z")) continue;
  const [unit, seconds] = units.find(([, size]) => age >= size) || units.at(-1);
  const count = Math.floor(age / seconds);
  time.textContent = `${count} ${unit}${count === 1 ? "" : "s"} ago`;
}
