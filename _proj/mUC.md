---
title: "Accelerating CAR-based Model-Checking with Multiple Unsatisfiable Cores"
venue: "SPIN 2025"
venue_full: "International Symposium on Model Checking Software"
date: 2025-03-26 12:00:00 +0800 # sorts the list
authors: ["Yibo Dong", "Xiwei Wu", "Jianwen Li†", "Geguang Pu", "Ofer Strichman"] # * equal contribution, † corresponding
summary: "Generates several unsatisfiable cores in linear time and adds them to the frames together."
links:
  - { name: PDF, url: "/assets/pdf/SPIN25.pdf" }
  - { name: Artifact, url: "https://zenodo.org/records/15227232" }
bibtex: |
  @inproceedings{dong2025muc,
    title = {Accelerating CAR-based Model-Checking with Multiple Unsatisfiable Cores},
    author = {Yibo Dong and Xiwei Wu and Jianwen Li and Geguang Pu and Ofer Strichman},
    booktitle = {International Symposium on Model Checking Software},
    year = {2025}
  }
---

## Abstract

Model checking is a framework for automated formal verification of transition systems, like hardware designs. Two leading model-checking techniques, PDR and CAR, are based on multiple calls to a SAT solver, for the purpose of finding a path to a bug or proving its absence. They build sequences of formulas, called frames, that represent approximated sets of states, e.g., a frame can contain an over-approximation of the states that can reach the negated property within a given number of steps. Part of the process is to make these sets more precise, i.e., less approximating, and this is done by strengthening the frames with negation of states that were proven to be spurious. A key component for performance is the ability of these engines to generalize those states and thus accelerate the process of making the frames more precise. This is done by strengthening them with the unsatisfiable cores that the SAT solver returns. In this work, we suggest several performance improvements to this process, most notably a technique for generating multiple such cores in linear time and adding them simultaneously to the frames. Our results show that our implementation of these techniques, on top of SimpleCAR, not only improves its performance, but also solves more (unsafe) cases than any other model-checker in the public domain, and solves instances from the HWMCC that no other model checker can solve, hence it contributes to the state-of-the-art.

![Solved instances over time](/assets/trail/fig/mUC.png)
*Unsafe instances solved over time by different model checkers.*
