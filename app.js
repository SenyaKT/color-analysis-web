const form = document.querySelector("#analysis");
const questions = document.querySelector("#questions");
const status = document.querySelector("#status");
const photo = document.querySelector("#photo");
const analyze = document.querySelector("#analyze");
const resultPanel = document.querySelector("#result");
let worker;

async function loadQuestions() {
  const response = await fetch("questions.json");
  if (!response.ok) throw new Error("Questionnaire unavailable");
  for (const question of await response.json()) {
    const row = document.createElement("div");
    row.className = "question";
    const label = document.createElement("label");
    label.htmlFor = question.key;
    label.textContent = question.text;
    const select = document.createElement("select");
    select.id = question.key;
    select.name = question.key;
    select.required = true;
    select.add(new Option("Choose an answer", ""));
    for (const [label, value] of question.options) {
      select.add(new Option(label, value));
    }
    row.append(label, select);
    questions.append(row);
  }
  form.hidden = false;
  status.textContent = "";
}

function swatch(color) {
  const box = document.createElement("div");
  box.className = "swatch";
  const chip = document.createElement("div");
  chip.className = "chip";
  chip.style.backgroundColor = color;
  box.append(chip, color);
  return box;
}

function showResult(result) {
  const title = document.querySelector("#season");
  title.textContent = "Your personal season: " + result.season_name;
  document.querySelector("#description").textContent = result.description;
  document.querySelector("#palette").replaceChildren(...result.best_colors.map(swatch));
  const outfits = result.outfit_combinations.map(colors => {
    const row = document.createElement("div");
    row.className = "swatches";
    row.append(...colors.map(swatch));
    return row;
  });
  document.querySelector("#outfits").replaceChildren(...outfits);
  form.reset();
  form.hidden = true;
  resultPanel.hidden = false;
  title.focus();
  window.scrollTo(0, 0);
}

function finish({ error, result }) {
  analyze.disabled = false;
  status.textContent = error ?? "";
  if (result) showResult(result);
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  const file = photo.files[0];
  const extension = file?.name.split(".").pop().toLowerCase();
  if (file && (!["jpg", "jpeg", "png"].includes(extension) || file.size > 15 * 1024 * 1024)) {
    finish({ error: "Choose a JPG or PNG up to 15 MB, or remove the photo to continue." });
    return;
  }
  analyze.disabled = true;
  status.textContent = "Running your analysis. The first run may take a moment.";
  try {
    worker ??= new Worker("analysis-worker.js");
    worker.onmessage = ({ data }) => finish(data);
    worker.onerror = () => {
      worker.terminate();
      worker = undefined;
      finish({ error: "The analysis couldn't load. Check your connection and try again." });
    };
    const bytes = file ? await file.arrayBuffer() : null;
    worker.postMessage({ answers: Object.fromEntries(new FormData(form)), photo: bytes, extension },
      bytes ? [bytes] : []);
  } catch (error) {
    finish({ error: "The analysis couldn't start. Please try again." });
  }
});

document.querySelector("#restart").addEventListener("click", () => {
  resultPanel.hidden = true;
  form.hidden = false;
  questions.querySelector("select").focus();
  window.scrollTo(0, 0);
});

loadQuestions().catch(() => {
  status.textContent = "The questionnaire couldn't load. Open the hosted site or use a local web server.";
});
