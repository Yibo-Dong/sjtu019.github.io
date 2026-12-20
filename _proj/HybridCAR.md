---
title: "Revisiting Assumptions Ordering in CAR-Based Model Checking"
venue: "IEEE TCAD 2025"
venue_full: "IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems"
date: 2025-03-08 12:00:00 +0800 # sorts the list
authors: ["Yibo Dong", "Yu Chen", "Jianwen Li†", "Geguang Pu†", "Ofer Strichman"] # * equal contribution, † corresponding
summary: "Explains why the order of assumptions matters so much to the SAT solver, and switches between orderings at runtime."
links:
  - { name: PDF, url: "/assets/pdf/TCAD25.pdf" }
  - { name: DOI, url: "https://doi.org/10.1109/TCAD.2025.3551658" }
  - { name: arXiv, url: "https://arxiv.org/abs/2411.00026" }
bibtex: |
  @article{dong2025hybridcar,
    title = {Revisiting Assumptions Ordering in CAR-Based Model Checking},
    author = {Yibo Dong and Yu Chen and Jianwen Li and Geguang Pu and Ofer Strichman},
    journal = {IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems},
    year = {2025}
  }
---

## Abstract

Model checking is an automatic formal verification technique that is widely used in hardware verification. The state-of-the-art complete model-checking techniques, based on IC3/PDR and its general variant CAR, are based on computing symbolically sets of under- and over-approximating state sets (called “frames”) with multiple calls to a SAT solver. The performance of those techniques is sensitive to the order of the assumptions with which the SAT solver is invoked, because it affects the unsatisfiable cores that it emits if the formula is unsatisfiable—which the solver emits when the formula is unsatisfiable—that crucially affect the search process. This observation was previously published (Dureja et al., 2020), where two partial assumption ordering strategies, intersection and rotation were suggested (partial in the sense that they determine the order of only a subset of the literals). In this article we extend and improve these strategies based on an analysis of the reason for their effectiveness. We prove that intersection is effective because of what we call locality of the cores, and our improved strategy is based on this observation. We conclude our paper with an extensive empirical evaluation of the various ordering techniques. One of our strategies, Hybrid-CAR, which switches between strategies at runtime, not only outperforms other, fixed ordering strategies, but also outperforms other state-of-the-art bug-finding algorithms, such as ABC-BMC.

![Example of the reordering strategy](/assets/trail/fig/HybridCAR.png)
*Example of the reordering strategy.*
