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

## Introduction

When a fibre-reinforced laminate is loaded rapidly, damage can develop in the fibres and matrix or spread along the interfaces between plies. The response depends on the stacking sequence, the material properties at the service temperature and how the load is transferred. This project examined these effects across a series of studies to establish what finite element models can explain about transient laminate behaviour and what assumptions matter when comparing designs.

## Methods

The studies used [progressive damage models][progressive-damage] that accounted for damage within and between plies, with predictions checked against published numerical or experimental benchmarks. They compared conventional and bioinspired stacking sequences, including a [helicoidal arrangement][fibonacci] ([Figure 1](#figure-1)), and examined [temperature-dependent properties][temperature] in basalt fibre–epoxy. A separate cross-ply study tested the sensitivity of the numerical response to how contact was represented.

{{< project-figure number="1" src="helicoidal-concept.png" alt="Side and isometric views of a coloured spiral used to illustrate the concept of a helicoidal layup." caption="A spiral illustrates the idea of rotating the fibre direction from one ply to the next in a helicoidal laminate." source="/publications/fibonacci-inspired-composite-laminates" credit="Dhari et al. (2021), Figure 3" >}}

## Findings and contribution

The progressive-damage study established a basis for comparing fibre arrangements, which the Fibonacci-inspired study extended by evaluating load, displacement, energy absorption and the distribution of damage across different layups ([Figure 2](#figure-2)). The basalt fibre–epoxy study showed why temperature and layup need to be considered together for the materials and conditions examined. The cross-ply study showed that contact assumptions affected how energy was distributed during loading. Taken together, the studies explain why a laminate comparison needs several response measures and a clear account of material and contact assumptions.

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
