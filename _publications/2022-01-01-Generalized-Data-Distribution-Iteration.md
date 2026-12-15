---
title: "Generalized Data Distribution Iteration"
collection: publications
permalink: /publication/2022-01-01-Generalized-Data-Distribution-Iteration
projectpage: "/projects/gdi/"
date: 2022-01-01
venue: 'International Conference on Machine Learning (<strong>ICML 2022</strong>)'
paperurl: 'https://proceedings.mlr.press/v162/fan22c.html'
citation: ' Jiajun Fan,  Changnan Xiao, &quot;Generalized Data Distribution Iteration.&quot; In the proceedings of International Conference on Machine Learning, ICML 2022, 17-23 July 2022, Baltimore, Maryland, USA, 2022.'
bibtex: |
  @inproceedings{DBLP:conf/icml/FanX22,
    author       = {Jiajun Fan and
                    Changnan Xiao},
    editor       = {Kamalika Chaudhuri and
                    Stefanie Jegelka and
                    Le Song and
                    Csaba Szepesv{\'{a}}ri and
                    Gang Niu and
                    Sivan Sabato},
    title        = {Generalized Data Distribution Iteration},
    booktitle    = {International Conference on Machine Learning, {ICML} 2022, 17-23 July
                    2022, Baltimore, Maryland, {USA}},
    series       = {Proceedings of Machine Learning Research},
    volume       = {162},
    pages        = {6103--6184},
    publisher    = {{PMLR}},
    year         = {2022},
    url          = {https://proceedings.mlr.press/v162/fan22c.html},
    timestamp    = {Tue, 12 Jul 2022 17:36:52 +0200},
    biburl       = {https://dblp.org/rec/conf/icml/FanX22.bib},
    bibsource    = {dblp computer science bibliography, https://dblp.org}
  }
film: "gdi"
---

GDI tackles sample efficiency and final performance at once by casting both as optimizing the training data distribution: it models and controls the capacity and diversity of the behavior policy and adapts its sampling distribution. Integrated into Generalized Policy Iteration, it yields operator-based versions of RL methods from DQN to Agent57 and surpasses 22 human world records on Atari with only 200M training frames.
