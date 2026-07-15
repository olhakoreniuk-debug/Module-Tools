const fs = require("node:fs");
function readFiles(filePaths) {
  return filePaths
    .map((filePath) => fs.readFileSync(filePath, "utf8"))
    .join("");
}
function numberAllLines(contents) {
  let lineNumber = 1;

  return contents.replace(/(^|\n)(?!$)/g, (lineStart) => {
    const number = String(lineNumber).padStart(6, " ");
    lineNumber += 1;

    return `${lineStart}${number}\t`;
  });
}
function numberNonEmptyLines(contents) {
  let lineNumber = 1;

  return contents.replace(/(^|\n)([^\n]*)/g, (line, lineStart, lineContent) => {
    const isEmpty = lineContent === "" || lineContent === "\r";

    if (isEmpty) {
      return line;
    }

    const number = String(lineNumber).padStart(6, " ");
    lineNumber += 1;

    return `${lineStart}${number}\t${lineContent}`;
  });
}
const args = process.argv.slice(2);
const option = args[0];
const hasOption = option === "-n" || option === "-b";
const filePaths = hasOption ? args.slice(1) : args;
const contents = readFiles(filePaths);

let output = contents;

if (option === "-n") {
  output = numberAllLines(contents);
}

if (option === "-b") {
  output = numberNonEmptyLines(contents);
}

process.stdout.write(output);