import Lean
open Lean
def hex (n : Nat) : String := String.ofList (Nat.toDigits 16 n)
def main : IO Unit := do
  let mut first := 0
  let mut firstNA := 0
  let mut rest := 0
  let mut restNA := 0
  let mut ranges : Array (Nat × Nat) := #[]
  let mut start : Option Nat := none
  let mut prev := 0
  for n in [0:0x110000] do
    if n.isValidChar then
      let c := Char.ofNat n
      let ok := isIdFirst c
      if ok then
        first := first + 1
        if n > 127 then firstNA := firstNA + 1
      if isIdRest c then
        rest := rest + 1
        if n > 127 then restNA := restNA + 1
      if ok && n > 127 then
        match start with
        | none =>
          start := some n
          prev := n
        | some s =>
          if n == prev + 1 then
            prev := n
          else
            ranges := ranges.push (s, prev)
            start := some n
            prev := n
  if let some s := start then ranges := ranges.push (s, prev)
  IO.println s!"isIdFirst: {first} (non-ASCII {firstNA}); isIdRest: {rest} (non-ASCII {restNA})"
  IO.println s!"non-ASCII isIdFirst ranges: {ranges.size}"
  for (a, b) in ranges do IO.println s!"{hex a} {hex b} ({b - a + 1})"
