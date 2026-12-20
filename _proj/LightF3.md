---
title: "LightF3: A Lightweight Fully-Process Formal Framework for Automated Verifying Railway Interlocking Systems"
venue: "ESEC/FSE 2023"
venue_full: "31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering"
date: 2023-12-03 12:00:00 +0800 # sorts the list
authors: ["Yibo Dong*", "Xiaoyu Zhang*", "Yicong Xu", "Chang Cai", "Yu Chen", "Weikai Miao", "Jianwen Li†", "Geguang Pu†"] # * equal contribution, † corresponding
summary: "Models railway interlocking systems and verifies them with state-of-the-art model checkers."
links:
  - { name: PDF, url: "/assets/pdf/FSE23.pdf" }
  - { name: DOI, url: "https://doi.org/10.1145/3611643.3613874" }
  - { name: Talk, url: "https://2023.esec-fse.org/details/fse-2023-industry/15/LightF3-A-Lightweight-Fully-Process-Formal-Framework-for-Automated-Verifying-Railway" }
  - { name: Demo, url: "https://github.com/Yibo-Dong/LightF3-illustration" }
  - { name: Benchmarks, url: "https://github.com/Yibo-Dong/InterlockingBench" }
bibtex: |
  @inproceedings{dong2023lightf3,
    title = {LightF3: A Lightweight Fully-Process Formal Framework for Automated Verifying Railway Interlocking Systems},
    author = {Yibo Dong and Xiaoyu Zhang and Yicong Xu and Chang Cai and Yu Chen and Weikai Miao and Jianwen Li and Geguang Pu},
    booktitle = {Proceedings of the 31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering},
    year = {2023}
  }
---

## Abstract

Interlocking has long played a crucial role in railway systems. Its functional correctness, particularly concerning safety, forms the foundation of the entire signaling system. To date, numerous efforts have been made to formally model and verify interlocking systems. However, two main problems persist in most prior work: (1) The formal description of the interlocking system heavily depends on reusing existing models, which often results in overgeneralization and failing to fully utilize the intrinsic characteristics of interlocking systems. (2) The verification techniques of current approaches may quickly become outdated, and there is no adaptable method to integrate state-of-the-art verification algorithms or tools.

To address the above issues, we present LightF3, a lightweight and fully-process formal framework for modeling and verifying railway interlocking systems. LightF3 provides RIS-FL, a formal language based on FQLTL (a variant of LTL) to model the system and its specifications. LightF3 transforms the RIS-FL model automatically to the aiger model, which is the mainstream input of state-of-the-art model checkers, and then invokes the most advanced checkers to complete the verification task. We evaluated LightF3 by testing five real station instances from our industrial partner, demonstrating its effectiveness as a new framework. Additionally, we analyzed the statistics of the verification results from different model-checking techniques, providing useful conclusions for both the railway interlocking and formal methods communities.

![Station topology](/assets/trail/fig/LightF3-topology.webp)
*Station topology.*

![Counterexample simulation](/assets/trail/fig/LightF3-cex.webp)
*Counterexample simulation.*
