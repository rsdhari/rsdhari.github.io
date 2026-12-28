---
title: Fibre-reinforced composite laminates under dynamic loading
date: 2021-01-09
summary: How fibre arrangement, temperature and damage progression affect the transient response of laminated composites.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: helicoidal-concept.png
  preview_only: true
---

When a fibre-reinforced laminate is loaded rapidly, damage can spread through the fibres, through the matrix or along the interfaces between plies. This project brought those mechanisms into finite element models and compared the predicted response with published benchmarks. The studies then investigated how temperature, fibre orientation and ply arrangement affected the calculated response. The layups included a bioinspired helicoidal arrangement ([Figure 1](#figure-1)).

{{< project-figure number="1" src="helicoidal-concept.png" alt="Side and isometric views of a coloured spiral used to illustrate the concept of a helicoidal layup." caption="A spiral illustrates the idea of rotating the fibre direction from one ply to the next in a helicoidal laminate." source="/publications/fibonacci-inspired-composite-laminates" credit="Dhari et al. (2021), Figure 3" >}}

## Findings

- **Layups affected different response measures in different ways.** The bioinspired laminate study compared load, displacement, energy absorption and the distribution of damage across four stacking approaches ([Figure 2](#figure-2)). Inspecting those measures together showed what a single performance metric could miss.
- **Temperature and layup both mattered.** The basalt fibre–epoxy study accounted for temperature-dependent constituent properties when evaluating transient response. Its predictions applied to the materials, layups and conditions examined in the study.
- **Contact assumptions changed the predicted response.** The cross-ply study showed that allowing deformation on both sides of the contact changed how the model distributed energy during impact.

{{< project-figure number="2" src="laminate-architectures.png" alt="Four computer-generated ply stacks with different arrangements of ply groups and fibre directions." caption="Examples of the four laminate architectures compared in the bioinspired stacking study." source="/publications/fibonacci-inspired-composite-laminates" credit="Dhari et al. (2021), Figure 5" >}}

## Related publications

- [A numerical study on cross ply laminates subjected to stray fragments impact loading][cross-ply]
- [Numerical investigation of Fibonacci series based bio-inspired laminates under impact loading][fibonacci]
- [The response of composite laminates subjected to blast and impact loading at various temperatures][temperature]
- [Progressive damage modeling and optimization of fibrous composites under ballistic impact loading][progressive-damage]

[cross-ply]: {{< relref "/publications/cross-ply-laminates-under-impact" >}}
[fibonacci]: {{< relref "/publications/fibonacci-inspired-composite-laminates" >}}
[temperature]: {{< relref "/publications/composite-laminate-response-at-temperature" >}}
[progressive-damage]: {{< relref "/publications/progressive-damage-in-fibrous-composites" >}}
