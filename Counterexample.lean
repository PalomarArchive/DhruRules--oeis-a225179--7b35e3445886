module

public import Std

/-! A kernel-checked counterexample to the conjectured interpretation of OEIS A225179.

The alphabet is `{0, ..., base - 1}`. A word of specified length `n` has a unique
code `< base ^ n` with the first letter in its units position. Supplying the
length retains leading or trailing zero letters. Any finite word can be relabeled
over such an alphabet without changing equality of its factors.
-/

@[expose] public section

namespace A225179

set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- The consecutive letters at positions `start` through `start + len - 1`. -/
def part (base word start len : Nat) : Nat :=
  (word / base ^ start) % base ^ len

/-- The prefix and suffix of each proper nonzero length must differ. -/
def unbordered (base word len : Nat) : Bool :=
  0 < len && (List.range (len - 1)).all fun i =>
    let k := i + 1
    part base word 0 k != part base word (len - k) k

/-- Distinct words of one length can be deduplicated by their codes. -/
def countAtLength (base word n len : Nat) : Nat :=
  let codes := (List.range (n - len + 1)).map (fun start => part base word start len)
  (codes.eraseDups.filter (fun c => unbordered base c len)).length

/-- Different lengths represent different factors even if their codes coincide. -/
def factorCount (base word n : Nat) : Nat :=
  ((List.range n).map (fun i => countAtLength base word n (i + 1))).sum

/-- Euclidean quotients, in the canonical finite continued fraction. -/
def quotients (x y : Nat) : List Nat :=
  if _hy : y = 0 then []
  else x / y :: quotients y (x % y)
termination_by y
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero _hy)

def score (p q : Nat) : Nat :=
  let cs := quotients q p
  2 + 2 * cs.sum - cs.getLast?.getD 0

/-- The OEIS formula for `n ≥ 3`. There is always a candidate `p = 1`. -/
def predicted (n : Nat) : Nat :=
  let ps := (List.range n).filter (fun p =>
    0 < p && p < n - p && Nat.gcd p (n - p) == 1)
  ((ps.map fun p => score p (n - p)).min?).getD 0

/-- A least attained count over all words on finite alphabets. -/
def IsMinimum (n k : Nat) : Prop :=
  (∀ base word : Nat, 2 ≤ base → word < base ^ n →
    unbordered base word n = true → k ≤ factorCount base word n) ∧
  (∃ base word : Nat, 2 ≤ base ∧ word < base ^ n ∧
    unbordered base word n = true ∧ factorCount base word n = k)

def conjecture : Prop := ∀ n : Nat, 3 ≤ n → IsMinimum n (predicted n)

def leftImage (letter : Bool) : List Bool := if letter then [false, true] else [false]
def rightImage (letter : Bool) : List Bool := if letter then [true] else [false, true]

def lift (steps : List (Bool → List Bool)) : List Bool :=
  steps.foldl (fun w f => w.flatMap f) [false, false, true, true]

/-- Start with `aabb` and apply L,R,L,R,R,L,L,R, in that order. -/
def witness : List Bool :=
  lift [leftImage, rightImage, leftImage, rightImage, rightImage, leftImage, leftImage, rightImage]

/-- The shorter word comes from the same seed by applying L,R,L,R,L. -/
def shortWitness : List Bool :=
  lift [leftImage, rightImage, leftImage, rightImage, leftImage]

def encodeBinary (w : List Bool) : Nat :=
  w.foldr (fun c rest => c.toNat + 2 * rest) 0

theorem witness_length : witness.length = 150 := by decide +kernel
theorem witness_in_range : encodeBinary witness < 2 ^ 150 := by decide +kernel
theorem witness_unbordered : unbordered 2 (encodeBinary witness) 150 = true := by decide +kernel
theorem predicted_value : predicted 150 = 24 := by decide +kernel
theorem witness_count : factorCount 2 (encodeBinary witness) 150 = 22 := by decide +kernel

/-- The length-150 binary word is an admissible witness whose count is 22 against a prediction of 24. -/
theorem length150_certificate :
    witness.length = 150 ∧ encodeBinary witness < 2 ^ 150 ∧
    unbordered 2 (encodeBinary witness) 150 = true ∧
    factorCount 2 (encodeBinary witness) 150 = 22 ∧ predicted 150 = 24 :=
  ⟨witness_length, witness_in_range, witness_unbordered, witness_count, predicted_value⟩

/-- This length-42 unbordered word has 16 distinct unbordered factors. Its two
halves contain 7 and 9 ones. This statement concerns the exhibited word. -/
theorem length42_certificate :
    shortWitness.length = 42 ∧ encodeBinary shortWitness < 2 ^ 42 ∧
    unbordered 2 (encodeBinary shortWitness) 42 = true ∧
    factorCount 2 (encodeBinary shortWitness) 42 = 16 ∧
    (shortWitness.take 21).count true = 7 ∧ (shortWitness.drop 21).count true = 9 := by
  decide +kernel

/-- The conjectured equality with the minimum over all finite alphabets fails. -/
theorem counterexample : ¬ conjecture := by
  intro h
  have bound := (h 150 (by decide)).1 2 (encodeBinary witness) (by decide)
    witness_in_range witness_unbordered
  rw [predicted_value, witness_count] at bound
  exact (by decide : ¬ (24 ≤ 22)) bound

#print axioms counterexample
#print axioms length150_certificate
#print axioms length42_certificate

end A225179
