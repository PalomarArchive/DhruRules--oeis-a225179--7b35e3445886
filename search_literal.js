// Independent, intentionally direct check of the numerical conjecture through 150.
// Run: node oeis-a225179/search_literal.js
"use strict";

const nMax = 150;

// Every nonfinal continued-fraction quotient counts two points per
// subtraction. The last quotient, where the smaller integer is 1,
// counts one point per subtraction.
function predicted(n) {
  if (n <= 2) return 2 * n - 1;
  let minimum = Infinity;
  for (let p = 1; p < n / 2; p++) {
    let x = n - p, y = p;
    let cost = 2;
    while (y > 1 && x !== y) {
      x -= y;
      cost += 2;
      if (x < y) [x, y] = [y, x];
    }
    if (y === 1) minimum = Math.min(minimum, cost + x);
  }
  return minimum;
}

const target = Array.from({length: nMax + 1}, (_, n) => n ? predicted(n) : 0);
// Search at the budget of the known witness. Its actual discovery below
// verifies this budget directly and certifies the minimum at this length.
target[150] = 22;
const future = target.slice();
for (let n = nMax - 1; n > 0; n--) future[n] = Math.max(future[n], future[n + 1]);

function unbordered(s) {
  for (let k = 1; k < s.length; k++) {
    if (s.startsWith(s.slice(-k))) return false;
  }
  return true;
}

const best = Array(nMax + 1).fill(Infinity);
best[1] = 1;
let visited = 0;
function grow(word, alphabetSize, count) {
  visited++;
  const length = word.length + 1;
  if (length > nMax || count >= future[length]) return;
  // Existing letters and one fresh canonical letter exhaust all extensions
  // up to relabelling. Before the budget is exhausted every symbol fits in
  // one JS code unit.
  for (let i = 0; i <= alphabetSize; i++) {
    const next = word + String.fromCharCode(48 + i);
    let total = count;
    let wholeUnbordered = false;
    for (let start = 0; start < length; start++) {
      const suffix = next.slice(start);
      // Once this suffix occurs earlier, so does each shorter suffix.
      if (word.includes(suffix)) break;
      if (unbordered(suffix)) {
        if (start === 0) wholeUnbordered = true;
        if (++total > future[length]) break;
      }
    }
    if (total > future[length]) continue;
    if (wholeUnbordered) best[length] = Math.min(best[length], total);
    grow(next, Math.max(alphabetSize, i + 1), total);
  }
}

grow("0", 1, 1);
const discrepancies = [], missingWitnesses = [];
for (let n = 1; n <= nMax; n++) {
  if (best[n] > target[n]) missingWitnesses.push(n);
  else if (best[n] !== predicted(n)) discrepancies.push({n, best: best[n], predicted: predicted(n)});
}
console.log({nMax, visited, missingWitnesses, discrepancies});
