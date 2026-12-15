---
title: "CryoGaussian: Heterogeneous Cryo-EM Reconstruction Made Explicit with Gaussian Splatting"
collection: publications
permalink: /publication/2026-11-19-CryoGaussian
date: 2026-11-19
venue: '<strong>arXiv</strong> preprint, 2026'
paperurl: 'https://arxiv.org/abs/2611.26128'
citation: 'Ziwen Wang, Jiajun Fan, Chaoran Cheng, Ruihan Guo, Yanru Qu, Juexiao Zhou, Ge Liu. &quot;CryoGaussian: Heterogeneous Cryo-EM Reconstruction Made Explicit with Gaussian Splatting.&quot; arXiv preprint arXiv:2611.26128, 2026.'
bibtex: |
  @misc{wang2026cryogaussianheterogeneouscryoemreconstruction,
        title={CryoGaussian: Heterogeneous Cryo-EM Reconstruction Made Explicit with Gaussian Splatting}, 
        author={Ziwen Wang and Jiajun Fan and Chaoran Cheng and Ruihan Guo and Yanru Qu and Juexiao Zhou and Ge Liu},
        year={2026},
        eprint={2611.26128},
        archivePrefix={arXiv},
        primaryClass={cs.CV},
        url={https://arxiv.org/abs/2611.26128}, 
  }
---

A Gaussian splatting method for heterogeneous cryo-EM reconstruction that fits an explicit Gaussian density directly to particle images through a differentiable rasterizer, with learned particle-image and per-Gaussian latents that modulate each Gaussian's position, amplitude and scale. On CryoBench it achieves state-of-the-art reconstruction accuracy for both compositional and conformational heterogeneity; on experimental data it resolves a rare 50S ribosomal state (1.3% of particles), and the optimized rasterizer cuts training time by 12.8-28.0×.
