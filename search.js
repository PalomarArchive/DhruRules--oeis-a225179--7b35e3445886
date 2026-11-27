// Exact enumeration of unbordered words, up to a permutation of the alphabet.
// Run this file with Node.js: node search.js 199
// For the OEIS supporting file, use: node a225179.js.txt 199
// Add --table to display each minimum, its multiplicity, and a witness.
"use strict";

const maximumLength = Number(process.argv[2] || 50);
if (!Number.isInteger(maximumLength) || maximumLength < 2 || maximumLength > 2000) {
  throw Error("The maximum length must be an integer between 2 and 2000.");
}
const withTable = process.argv.includes("--table");

function predictedMinimum(n) {
  if (n <= 2) return n === 1 ? 1 : 3;
  let best = Infinity;
  for (let p = 1; 2 * p < n; p++) {
    let a = n - p, b = p, sum = 0, last;
    while (b > 0) {
      last = Math.floor(a / b);
      sum += last;
      [a, b] = [b, a % b];
    }
    if (a === 1) best = Math.min(best, 2 + 2 * sum - last);
  }
  return best;
}

const predicted = Array.from({ length: maximumLength + 1 }, (_, n) => n ? predictedMinimum(n) : 0);
const cap = Math.max(...predicted.slice(1));
// A future whole unbordered word adds a factor longer than every factor so far.
const futureCap = predicted.slice();
for (let i = maximumLength - 1; i >= 0; i--) {
  futureCap[i] = Math.max(futureCap[i], futureCap[i + 1]);
}
const best = Array(maximumLength + 1).fill(Infinity);
const multiplicity = Array(maximumLength + 1).fill(0);
const nonChristoffel = Array(maximumLength + 1).fill(0);
const example = Array(maximumLength + 1);
const exampleNonChristoffel = Array(maximumLength + 1);
const word = new Uint16Array(maximumLength);
const failure = new Uint16Array(maximumLength);
// commonSuffix[i][j] compares the prefixes ending at i and j, with j < i.
const commonSuffix = Array.from({length: maximumLength}, (_, i) => new Uint16Array(i));
let visited = 0, tested = 0;

// Test whether this normalized word is a lower Christoffel word or its
// image under reversal and renaming. For n > 1 a normalized binary
// unbordered word starts with 0 and ends with 1, leaving two orientations.
function isChristoffel(n, alphabetSize) {
  if (n === 1) return true;
  if (alphabetSize !== 2) return false;
  let ones = 0;
  for (let i = 0; i < n; i++) ones += word[i];
  let a = n, b = ones;
  while (b) [a, b] = [b, a % b];
  if (a !== 1) return false;
  // Reverse-complementing a lower Christoffel word gives the lower
  // Christoffel word of the complementary weight.
  for (let i = 0; i < n; i++) {
    if (word[i] !== Math.floor((i + 1) * ones / n) - Math.floor(i * ones / n)) return false;
  }
  return true;
}

function witness(n) {
  return Array.from(word.subarray(0, n)).join("");
}

function record(n, alphabetSize, count) {
  if (count > predicted[n] || count > best[n]) return;
  if (count < best[n]) {
    best[n] = count;
    multiplicity[n] = 0;
    nonChristoffel[n] = 0;
    example[n] = witness(n);
    exampleNonChristoffel[n] = null;
  }
  multiplicity[n]++;
  if (!isChristoffel(n, alphabetSize)) {
    nonChristoffel[n]++;
    if (exampleNonChristoffel[n] === null) exampleNonChristoffel[n] = witness(n);
  }
}

function extend(n, alphabetSize, count) {
  visited++;
  if (n === maximumLength || count >= futureCap[n + 1]) return;
  for (let c = 0; c <= alphabetSize; c++) {
    tested++;
    word[n] = c;
    // All factors that appear for the first time must be suffixes. A suffix
    // of length l is new precisely when l exceeds the longest repeated suffix.
    let longestRepeated = 0;
    for (let j = 0; j < n; j++) {
      const run = c !== word[j] ? 0 : j === 0 ? 1 : 1 + commonSuffix[n - 1][j - 1];
      commonSuffix[n][j] = run;
      if (run > longestRepeated) longestRepeated = run;
    }
    // The prefix function of the reversed word detects a border of each
    // suffix. A length-one prefix has no border.
    let nextCount = count + Number(longestRepeated === 0);
    let k = 0;
    const limit = futureCap[n + 1];
    for (let j = 1; j <= n && nextCount <= limit; j++) {
      const letter = word[n - j];
      while (k && letter !== word[n - k]) k = failure[k - 1];
      if (letter === word[n - k]) k++;
      failure[j] = k;
      if (k === 0 && j + 1 > longestRepeated) nextCount++;
    }
    if (nextCount > limit) continue;
    const nextSize = Math.max(alphabetSize, c + 1);
    if (k === 0) record(n + 1, nextSize, nextCount);
    extend(n + 1, nextSize, nextCount);
  }
}

record(1, 1, 1);
extend(1, 1, 1);
const discrepancies = [], nonChristoffelMinimizers = [], missingWitnesses = [];
for (let n = 1; n <= maximumLength; n++) {
  if (!Number.isFinite(best[n])) {
    missingWitnesses.push(n);
  } else if (best[n] !== predicted[n]) {
    discrepancies.push({n, predicted:predicted[n], best:best[n], multiplicity:multiplicity[n], witness:example[n]});
  }
  if (nonChristoffel[n]) nonChristoffelMinimizers.push({n, count:nonChristoffel[n], witness:exampleNonChristoffel[n]});
  if (withTable) console.log(n, predicted[n], best[n], multiplicity[n], example[n]);
}
console.log(JSON.stringify({
  maximumLength, cap, visited, tested, lengthsWithWitness: maximumLength - missingWitnesses.length,
  missingWitnesses, discrepancies, nonChristoffelMinimizers
}));
