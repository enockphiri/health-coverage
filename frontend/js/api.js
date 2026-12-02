// Change this in one place if the backend moves.
const API_BASE = "https://health-coverage.onrender.com";

async function apiGet(path) {
  const res = await fetch(API_BASE + path);
  if (!res.ok) {
    let msg = "API error " + res.status;
    try { msg = (await res.json()).error || msg; } catch (e) {}
    throw new Error(msg);
  }
  return res.json();
}