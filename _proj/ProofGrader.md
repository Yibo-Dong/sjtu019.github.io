---
title: "Automatic Correcting of Basic Math Proofs"
kind: project # no paper: listed under "Other projects"
venue: "2019"
period: "Mar 2019 to Sep 2019"
people: "With Lingfeng Guo, supervised by <a href=\"https://jhc.sjtu.edu.cn/people/members/qinxiang-cao.html\">Qinxiang Cao</a>"
date: 2019-09-30 12:00:00 +0800 # sorts the list
summary: "Grades proofs about limits, written in Chinese, by translating them to Coq."
---

## About

Our work aimed to design an automatic grading tool for mathematical proofs written with Chinese keywords. This tool reads mathematical proofs concerning the properties of limits, written in Chinese and Markdown formulas, and validates them.

This is joint work with my labmate Lingfeng Guo. I was responsible for designing the parser for mathematical proofs with Chinese keywords and implementing the translation from input to formal proofs in Coq. By leveraging Coq library components developed by collaborators, we achieved automatic grading. We completed a demo and presented it internally within the lab.

![Input proof and generated Coq file](/assets/trail/fig/ProofGrader.webp)
*The input proof and the corresponding Coq file generated.*
