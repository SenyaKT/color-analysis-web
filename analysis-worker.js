const runtimeUrl = "https://cdn.jsdelivr.net/pyodide/v0.28.3/full/";
let runtime;
let photoTools;

async function copyPythonFile(py, name) {
  const response = await fetch(name);
  if (!response.ok) throw new Error("Could not load the analysis files.");
  py.FS.writeFile(name, new Uint8Array(await response.arrayBuffer()));
}

async function startRuntime() {
  importScripts(runtimeUrl + "pyodide.js");
  const py = await loadPyodide({ indexURL: runtimeUrl });
  await copyPythonFile(py, "season_dict.py");
  return py;
}

async function loadPhotoTools(py) {
  await py.loadPackage("opencv-python");
  await copyPythonFile(py, "color_analyzer.py");
}

self.onmessage = async ({ data: { answers, photo, extension } }) => {
  let phase = "loading";
  try {
    runtime ??= startRuntime().catch(error => {
      runtime = undefined;
      throw error;
    });
    const py = await runtime;
    let wristData = null;
    if (photo) {
      photoTools ??= loadPhotoTools(py).catch(error => {
        photoTools = undefined;
        throw error;
      });
      await photoTools;
      phase = "photo";
      const file = "/wrist." + extension;
      py.FS.writeFile(file, new Uint8Array(photo));
      const scope = py.toPy({ file });
      try {
        wristData = py.runPython(`
import json
from color_analyzer import WristColorAnalyzer
def analyze_photo(file):
    analyzer = WristColorAnalyzer(file)
    try:
        analyzer.analyze()
    except ValueError as error:
        return {"error": str(error)}
    return analyzer.get_results()

json.dumps(analyze_photo(file))
`, { globals: scope });
      } finally {
        scope.destroy();
        py.FS.unlink(file);
      }
      const parsed = JSON.parse(wristData);
      if (parsed.error) {
        self.postMessage({ error: parsed.error });
        return;
      }
    }

    phase = "analysis";
    const scope = py.toPy({
      answers_json: JSON.stringify(answers),
      wrist_json: wristData ?? "null",
    });
    try {
      const result = py.runPython(`
import json
from season_dict import classify_season
json.dumps(classify_season(json.loads(answers_json), json.loads(wrist_json)))
`, { globals: scope });
      self.postMessage({ result: JSON.parse(result) });
    } finally {
      scope.destroy();
    }
  } catch (error) {
    console.error(error);
    const messages = {
      loading: "The analysis couldn't load. Check your connection and try again.",
      photo: "The photo couldn't be read. Try another JPG or PNG, or continue without one.",
      analysis: "The analysis couldn't finish. Please try again.",
    };
    self.postMessage({ error: messages[phase] });
  }
};
