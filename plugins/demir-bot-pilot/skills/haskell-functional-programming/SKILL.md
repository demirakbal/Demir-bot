---
name: haskell-functional-programming
description: Explain, write and review Haskell functions. Use for type inference, pattern matching, higher-order functions, folds, recursion, laziness, GHC errors and exercises with restrictions on permitted techniques.
---

# Haskell and functional programming

Start with the requested outcome. For a hint, identify the next step and leave the rest to the learner. For a review, diagnose the supplied code first. For an implementation, preserve the declared signature, module exports, starter definitions and input/output format.

## Work from the types

1. Read the actual signature, examples, imports and constraints. Use the project's compiler and extensions when specified. Respect restrictions such as no explicit recursion, no indexing or Prelude only. Never assume a particular course, library or compiler version.
2. Identify the shape of the input and result. For a type error, show the expected and inferred types at the smallest conflicting expression. Explain which argument, pattern or result caused the mismatch.
3. Choose the simplest permitted construction. Use a pattern match for distinct constructors, a map for one output per input, a filter for selection or a fold for accumulation. Explain how each step transforms the value. Preserve order and duplicates unless the contract says otherwise.
4. Check empty and singleton inputs by reasoning. Consider missing values, pattern coverage and infinite lists when relevant. Avoid partial operations such as head or (!!) on unconstrained input. If a given signature cannot represent failure, identify the missing precondition before changing it.
5. For performance questions, distinguish evaluation from construction. Trace which part of the list a consumer demands, whether the combining function needs its second argument and whether intermediate results accumulate.

## Worked example

A learner asks for the first matching value without indexing or explicit recursion.

```haskell
firstMatch :: (a -> Bool) -> [a] -> Maybe a
firstMatch p = foldr step Nothing
  where
    step x rest = if p x then Just x else rest
```

The accumulator has type `Maybe a`. On an empty list the result is `Nothing`. For `firstMatch even [1,4,6]`, the first step needs the rest because 1 is odd. At 4 the result is `Just 4`, so the function never needs to inspect 6. The same reasoning gives `Just 4` for `firstMatch even (1 : 4 : undefined)`. An infinite input with no match may never produce a result.

## Deliver the requested help

Keep examples separate from submission code. If the task asks for an explanation only, leave files unchanged. Run compiler checks or tests only when requested. Use the project's existing commands and report what actually ran. Label manual reductions as reasoning. Keep personal notes, course materials and grader details outside shared examples.
