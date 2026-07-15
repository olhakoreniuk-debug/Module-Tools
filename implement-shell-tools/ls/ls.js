const fs = require("node:fs");

const args = process.argv.slice(2);

const onePerLine = args.includes("-1");
const showAll = args.includes("-a");

const paths = args.filter((argument) => !argument.startsWith("-"));

if (paths.length === 0) {
  paths.push(".");
}

function formatEntries(entries) {
  const separator = onePerLine ? "\n" : "  ";
  return entries.join(separator);
}

function readDirectory(directoryPath) {
  let entries = fs.readdirSync(directoryPath);

  if (showAll) {
    entries = [".", "..", ...entries];
  } else {
    entries = entries.filter((entry) => !entry.startsWith("."));
  }

  return entries.sort();
}

const filePaths = [];
const directoryPaths = [];

for (const itemPath of paths) {
  const stats = fs.statSync(itemPath);

  if (stats.isDirectory()) {
    directoryPaths.push(itemPath);
  } else {
    filePaths.push(itemPath);
  }
}

const sections = [];

if (filePaths.length > 0) {
  sections.push(formatEntries(filePaths));
}

for (const directoryPath of directoryPaths) {
  const entries = readDirectory(directoryPath);
  const contents = formatEntries(entries);

  if (paths.length > 1) {
    sections.push(`${directoryPath}:\n${contents}`);
  } else {
    sections.push(contents);
  }
}

process.stdout.write(`${sections.join("\n\n")}\n`);