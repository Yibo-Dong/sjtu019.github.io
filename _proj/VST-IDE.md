---
title: "An Annotated Variant of CompCert Clightgen"
kind: project # no paper: listed under "Other projects"
venue: "2019 to 2020"
period: "Oct 2019 to Jan 2020"
people: "Supervised by <a href=\"https://jhc.sjtu.edu.cn/people/members/qinxiang-cao.html\">Qinxiang Cao</a>"
date: 2020-01-31 12:00:00 +0800 # sorts the list
summary: "Lets C programmers write proof hints as comments, so that VST can finish the proofs automatically."
---

## About

In CompCert, the verified compiler, Clightgen can automatically generate the correctness proofs (written in Coq) that need to be done for C programs.

My work aimed to allow users to provide auxiliary proof information in the form of comments within the C program, thereby enabling VST to automatically complete the proofs. I extended the annotation syntax based on a basic version of VST-A, implemented the collection and parsing of out-of-function annotations on the Clight syntax tree, and ultimately generated the corresponding Coq commands automatically.

Based on this, we made a demo called **VST-IDE** that enables interpretive verification of annotated C programs.

![VST-IDE](/assets/trail/fig/VST-IDE.webp)
*VST-IDE.*
