---
title: Fibre-reinforced composite laminates under dynamic loading
date: 2021-01-09
summary: How fibre arrangement, temperature and damage progression affect the transient response of laminated composites.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: laminate-architectures.png
  preview_only: true
---

## Introduction

When a fibre-reinforced laminate is loaded rapidly, damage can develop in the fibres and matrix or spread along the interfaces between plies. The response depends on the stacking sequence, the material properties at the service temperature and how the load is transferred. This project examined these effects across a series of studies to establish what finite element models can explain about transient laminate behaviour and what assumptions matter when comparing designs.

## Methods

The [progressive-damage and optimisation study][progressive-damage] and the [bioinspired stacking study][fibonacci] used Abaqus/Explicit with a Fortran VUMAT material subroutine. The optimisation study varied the stacking sequence of carbon fibre–epoxy laminates. The bioinspired study modelled glass fibre-reinforced polymer laminates using an elastoplastic formulation. Both studies used Dyneema fibre–epoxy laminates as experimental benchmarks. Their continuum damage models used separate criteria for fibre and matrix failure in tension and compression, with progressive stiffness degradation after damage initiated. A surface-based cohesive model represented delamination between plies using the Benzeggagh–Kenane mixed-mode fracture criterion.

Python scripts automated model setup and job execution for different layups. The optimisation study linked Abaqus/Explicit to the DEAP evolutionary optimisation library and read the Abaqus output database to evaluate candidate stacking sequences. The bioinspired study compared four Fibonacci-based architectures ([Figure 1](#figure-1)) with conventional cross-ply and quasi-isotropic layups.

The [temperature study][temperature] estimated temperature-dependent lamina properties for basalt fibre–epoxy using micromechanics and Huang’s bridging model. VUMAT implemented the elastoplastic continuum damage model, and the VDLOAD subroutine applied the transient pressure in the blast simulations. The [cross-ply study][cross-ply] modelled glass fibre–polypropylene laminates using elastoplastic progressive damage and cohesive interfaces. It compared rigid and deformable impactors to examine how that idealisation influenced the laminate response. Predictions were checked against published experimental or numerical benchmarks.

{{< project-figure number="1" src="laminate-architectures.png" alt="Four computer-generated ply stacks with different arrangements of ply groups and fibre directions." caption="The four laminate architectures compared in the bioinspired stacking study." source="/publications/fibonacci-inspired-composite-laminates" credit="Dhari, Patel, Wang and Hazell (2021), Figure 5" >}}

## Findings and contribution

The progressive-damage study compared predicted damage on the front and back faces of the laminates with experimental observations ([Figure 2](#figure-2)). The Fibonacci-inspired study extended the comparison across layups using load, displacement, energy absorption and the distribution of damage. The basalt fibre–epoxy study showed why temperature and layup need to be considered together for the materials and conditions examined. The cross-ply study showed that contact assumptions affected how energy was distributed during loading. Taken together, the studies explain why a laminate comparison needs several response measures and a clear account of material and contact assumptions.

{{< project-figure number="2" src="laminate-damage-comparison.png" alt="Experimental photographs on the left and simulated damage contours on the right for the front and back faces of the 2D/epoxy and 4D/epoxy laminates." caption="Observed damage (left) and simulated damage (right) on the front and back faces of the 2D/epoxy and 4D/epoxy laminates." source="/publications/progressive-damage-in-fibrous-composites" credit="Dhari, Patel, Wang and Hazell (2021), Figure 6" >}}

## Related publications

- [A numerical study on cross ply laminates subjected to stray fragments impact loading][cross-ply]
- [Numerical investigation of Fibonacci series based bio-inspired laminates under impact loading][fibonacci]
- [The response of composite laminates subjected to blast and impact loading at various temperatures][temperature]
- [Progressive damage modeling and optimization of fibrous composites under ballistic impact loading][progressive-damage]

[cross-ply]: {{< relref "/publications/cross-ply-laminates-under-impact" >}}
[fibonacci]: {{< relref "/publications/fibonacci-inspired-composite-laminates" >}}
[temperature]: {{< relref "/publications/composite-laminate-response-at-temperature" >}}
[progressive-damage]: {{< relref "/publications/progressive-damage-in-fibrous-composites" >}}
