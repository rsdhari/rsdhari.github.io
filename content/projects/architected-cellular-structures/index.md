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

This project brings together two studies of how the three-dimensional shape of a cell changes its mechanical response. The scutoid study used a shape found in epithelial tissues ([Figure 1](#figure-1)) to examine wall buckling during compression. The elongated-dodecahedron study examined how strut geometry and porosity changed the elastic response of a porous lattice.

{{< project-figure number="1" src="scutoid-prototypes.png" alt="A digital model and a photograph of a pair of interlocking scutoid prototypes." caption="A digital model and a printed pair of scutoids. The shape allows neighbouring cells to meet differently along their height." source="/publications/scutoid-based-cellular-structures" credit="Dhari and Patel (2022), Figure 2" >}}

## Findings

- **The location of a vertex changed how scutoid walls buckled.** Moving the transition vertex in a four-cell assembly changed the predicted crushing force and the order in which the walls buckled.
- **Porosity and aspect ratio affected lattice stiffness.** Higher porosity reduced the simulated stiffness of the elongated-dodecahedron unit cell ([Figure 2](#figure-2)). At intermediate porosities, increasing the aspect ratio generally increased stiffness as the struts deformed more by stretching and less by bending.
- **Geometry and parent material influenced different parts of the response.** Cell geometry produced directional differences in the elastic response, while the parent material’s Poisson’s ratio had a stronger influence on the volumetric response. These results describe the simulated elastic unit cells.

{{< project-figure number="2" src="elongated-dodecahedron.png" alt="Finite element mesh of an elongated-dodecahedron cell built from interconnected cylindrical struts." caption="A representative finite element mesh of the elongated-dodecahedron unit cell used in the elastic simulations." source="/publications/elongated-dodecahedron-porous-structures" credit="Pal et al. (2026), Figure 1" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Related publications

- [Numerical evaluation of elongated dodecahedron porous structures][dodecahedron]
- [On the crushing behaviour of scutoid-based bioinspired cellular structures][scutoid]

[dodecahedron]: {{< relref "/publications/elongated-dodecahedron-porous-structures" >}}
[scutoid]: {{< relref "/publications/scutoid-based-cellular-structures" >}}
