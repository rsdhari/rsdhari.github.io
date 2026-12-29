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

The scutoid study used finite element models of a four-cell assembly and varied the position of the transition vertex where neighbouring cells change contact along their height ([Figure 1, left](#figure-1)). The simulations represented 2024-O aluminium alloy using the Johnson–Cook plasticity model.

The elongated-dodecahedron study varied porosity, strut aspect ratio and parent material in finite element models of a lattice unit cell. The struts were modelled as isotropic linear-elastic solids. The six candidate implant materials were Ti–6Al–4V, a cobalt–chromium–molybdenum alloy, calcium hydroxyapatite, silicon carbide, ultra-high-molecular-weight polyethylene (UHMWPE) and polylactic acid (PLA). The predicted elastic properties were checked against analytical estimates and published trends.

{{< project-figure number="1"
    src="scutoid-prototypes.png" alt="A digital model and a photograph of a pair of interlocking scutoid prototypes."
    caption="A digital model and a printed pair of interlocking scutoids (left) and a finite element mesh of an elongated-dodecahedron unit cell (right)."
    source="/publications/scutoid-based-cellular-structures" credit="Dhari and Patel (2022), Figure 2"
    second_src="elongated-dodecahedron.png" second_alt="Finite element mesh of an elongated-dodecahedron cell built from interconnected cylindrical struts."
    second_source="/publications/elongated-dodecahedron-porous-structures" second_credit="Pal et al. (2026), Figure 1"
    second_license="https://creativecommons.org/licenses/by/4.0/" second_license_name="CC BY 4.0"
>}}

## Findings and contribution

Moving the scutoid’s transition vertex changed both the predicted crushing force and the sequence of wall buckling. In the elongated-dodecahedron lattice ([Figure 1, right](#figure-1)), porosity governed much of the stiffness change, while increasing the aspect ratio at intermediate porosities shifted deformation towards strut stretching and generally stiffened the cell. Cell geometry also produced directional differences, while the parent material’s Poisson’s ratio had a stronger influence on volumetric response. Together, the studies show how a local feature can govern the sequence of collapse and how the geometry of an entire unit cell can govern its elastic response.

## Related publications

- [Numerical evaluation of elongated dodecahedron porous structures][dodecahedron]
- [On the crushing behaviour of scutoid-based bioinspired cellular structures][scutoid]

[dodecahedron]: {{< relref "/publications/elongated-dodecahedron-porous-structures" >}}
[scutoid]: {{< relref "/publications/scutoid-based-cellular-structures" >}}
