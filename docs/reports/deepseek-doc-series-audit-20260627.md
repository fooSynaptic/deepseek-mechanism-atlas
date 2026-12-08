# Editorial audit of the series

> [← Atlas contents](../README.md)

The June 27, 2026 review traced links from the architecture overview to the mechanism notes, question pages and supporting figures. It identified several places where the same calculation was explained in different chapters.

## Where the explanations belong

The FP8 note owns the scaling and accumulation discussion. The V3 chapter explains why precision matters for that release. Separate questions define MMA and work through partial-sum drift. The routing note owns the correction bias, while the sequence-level loss has its own derivation.

The review also connected the RL and DSA entry pages to the architecture overview and linked the Engram reading guide to the reference implementation. For future changes, check the source wiki and the generated book independently. A valid Markdown path can still point to a chapter missing from the sidebar.
