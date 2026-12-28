---
title: Geometry and mechanics of architected cellular structures
date: 2026-06-02
summary: How local geometry governs crushing in scutoid-inspired cells and elastic stiffness in elongated-dodecahedron lattices.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: scutoid-prototypes.png
  preview_only: true
---

## Introduction

Small changes to a cell’s three-dimensional shape can change how a cellular structure carries load. This project asked which features of that shape control the response, using two architectures that deform in different ways. The [scutoid][scutoid], a shape found in epithelial tissues, provided a way to study local wall buckling during compression. The [elongated dodecahedron][dodecahedron] provided a way to study how strut geometry and porosity determine the elastic properties of a lattice.

## Methods

The scutoid study used finite element models of a four-cell assembly and varied the position of the transition vertex where neighbouring cells change contact along their height ([Figure 1](#figure-1)). The elongated-dodecahedron study varied porosity, strut aspect ratio and parent material in finite element models of a lattice unit cell. It compared the predicted elastic properties with analytical estimates and published trends.

{{< project-figure number="1" src="scutoid-prototypes.png" alt="A digital model and a photograph of a pair of interlocking scutoid prototypes." caption="A digital model and a printed pair of scutoids. The shape allows neighbouring cells to meet differently along their height." source="/publications/scutoid-based-cellular-structures" credit="Dhari and Patel (2022), Figure 2" >}}

## Findings and contribution

Moving the scutoid’s transition vertex changed both the predicted crushing force and the sequence of wall buckling. In the elongated-dodecahedron lattice ([Figure 2](#figure-2)), porosity governed much of the stiffness change, while increasing the aspect ratio at intermediate porosities shifted deformation towards strut stretching and generally stiffened the cell. Cell geometry also produced directional differences, while the parent material’s Poisson’s ratio had a stronger influence on volumetric response. Together, the studies show how a local feature can govern the sequence of collapse and how the geometry of an entire unit cell can govern its elastic response.

{{< project-figure number="2" src="elongated-dodecahedron.png" alt="Finite element mesh of an elongated-dodecahedron cell built from interconnected cylindrical struts." caption="A representative finite element mesh of the elongated-dodecahedron unit cell used in the elastic simulations." source="/publications/elongated-dodecahedron-porous-structures" credit="Pal et al. (2026), Figure 1" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Related publications

- [Numerical evaluation of elongated dodecahedron porous structures][dodecahedron]
- [On the crushing behaviour of scutoid-based bioinspired cellular structures][scutoid]

[dodecahedron]: {{< relref "/publications/elongated-dodecahedron-porous-structures" >}}
[scutoid]: {{< relref "/publications/scutoid-based-cellular-structures" >}}
