const fs = require("node:fs");

const args = process.argv.slice(2);

const countLines = args.includes("-l");
const countWords = args.includes("-w");
const countBytes = args.includes("-c");
const hasFlags = countLines || countWords || countBytes;

const filePaths = args.filter((argument) => !argument.startsWith("-"));

function countFile(filePath) {
  const buffer = fs.readFileSync(filePath);
  const contents = buffer.toString("utf8");

  return {
    lines: buffer.filter((byte) => byte === 10).length,
    words: contents.match(/\S+/g)?.length ?? 0,
    bytes: buffer.length,
    name: filePath,
  };
}

const selectedCounts = [];

if (!hasFlags || countLines) {
  selectedCounts.push("lines");
}

if (!hasFlags || countWords) {
  selectedCounts.push("words");
}

if (!hasFlags || countBytes) {
  selectedCounts.push("bytes");
}

const results = filePaths.map(countFile);

if (results.length > 1) {
  results.push({
    lines: results.reduce((total, result) => total + result.lines, 0),
    words: results.reduce((total, result) => total + result.words, 0),
    bytes: results.reduce((total, result) => total + result.bytes, 0),
    name: "total",
  });
}

const widths = selectedCounts.map((countName) =>
  Math.max(...results.map((result) => String(result[countName]).length)),
);

for (const result of results) {
  const counts = selectedCounts.map((countName, index) =>
    String(result[countName]).padStart(widths[index], " "),
  );

  console.log(`${counts.join(" ")} ${result.name}`);
}