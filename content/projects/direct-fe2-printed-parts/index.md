---
title: Predicting failure in 3D-printed parts with Direct FE²
date: 2025-04-25
summary: How raster orientation, inter-raster regions and the treatment of damage affect failure predictions for fused-filament fabricated parts.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: raster-to-model.png
  focal_point: Top
  preview_only: true
---

## Introduction

A part made by fused-filament fabrication can fail through its deposited rasters or along the interfaces between them. Which path it takes depends in part on the angle between the rasters and the load, and defects such as voids can alter local stresses. This doctoral project used [Direct FE²][failure] to ask how much of the printed microstructure a model needs to resolve to predict where damage starts and how it develops into specimen-scale failure.

## Methods

The studies used microscopy to distinguish the deposited rasters from the regions between them in printed polylactic acid (PLA) and to build representative volume elements (RVEs) ([Figure 1](#figure-1)). In Direct FE², each Gauss integration point of the structural mesh is assigned an RVE that explicitly models both regions. Multipoint constraints tie the RVE boundary displacements to the nodal displacements of the parent element, and Abaqus/Standard solves the structural and microscale problems together.

The structural model obtains its internal virtual work by summing the RVEs’ contributions over all Gauss points, as set out in [Eq. (10) of the 2024 Direct FE² paper][failure]. [Equation (11)][failure] gives the thickness scaling for the planar model, *h* = *J*ω / *S*, where *J* is the determinant of the parent element’s Jacobian at the Gauss point, ω is the quadrature weight and *S* is the RVE’s in-plane area. This makes each RVE’s volume match the portion of the parent element represented by its Gauss point, so that microscale and macroscale virtual work are consistent under the Hill–Mandel condition.

Python scripts in Abaqus/CAE automated the placement and scaling of the RVEs and the generation of the multipoint constraints. The [2024 failure study][failure] used a transversely isotropic elastoplastic formulation with Hill’s anisotropic yield criterion and isotropic hardening. A maximum-stress criterion triggered element elimination through USDFLD, allowing failure in the raster or inter-raster regions to affect the specimen-scale response. The model was assessed against tensile tests at different raster angles and compression tests on printed honeycombs.

The [void study][voids] used isotropic elastoplasticity with von Mises yielding, isotropic hardening and progressive damage for PLA coupons with and without deliberately introduced voids. The [regularisation study][regularisation] used a transversely isotropic elastic continuum damage model with separate in-layer and inter-layer damage variables for printed PLA+. The regularisation schemes were assessed against tensile tests on double-notched specimens.

{{< project-figure number="1" src="raster-to-model.png" alt="Microscope images, binary segmentations and finite element meshes for 0° and 90° raster orientations." caption="Microscope images (left) were segmented (centre) to build representative volume elements (right) for 0° and 90° rasters." source="/publications/direct-fe2-failure-prediction" credit="Dhari et al. (2024), Figure 3" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Findings and contribution

The void study showed that resolving the local stress field around a defect did not guarantee an accurate prediction of specimen stiffness. The raster-angle study then identified a transition between intra-raster and inter-raster failure ([Figure 2](#figure-2)), although predictions of final strain had large errors at intermediate angles. The regularisation study showed that numerical stabilisation could also change the predicted fracture mechanism, with the choice of scheme depending on raster orientation and ductility. Together, the studies show where explicit microstructure adds insight and why both the force response and failure pattern are needed to assess the model.

{{< project-figure number="2" src="fracture-comparison.png" alt="Seven raster angles compared across conventional finite element simulations, Direct FE² constituent-scale failure predictions and photographs of fractured tensile specimens." caption="Fracture patterns across seven raster angles, from conventional finite element simulations (top), Direct FE² (middle) and tensile tests (bottom)." source="/publications/direct-fe2-failure-prediction" credit="Dhari et al. (2024), Figure 7" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Supervision and funding

This project was completed as part of Rahul Singh Dhari’s PhD at Griffith University under the supervision of [Dr Zia Javanbakht][zia] and [Associate Professor Wayne Hall][wayne]. The doctoral research was supported by the [Griffith University Postgraduate Research Scholarship][guprs] (GUPRS) and the [Griffith University International Postgraduate Research Scholarship][guiprs] (GUIPRS).

## Related publications

- [Direct FE² failure prediction of fused-filament fabricated parts][failure]
- [Regularisation in Direct FE² multiscale modelling of fused-filament fabricated parts][regularisation]
- [Direct FE² failure modelling of fused-filament fabricated structures][thesis]
- [Direct FE² analysis of additively manufactured parts with voids][voids]

[failure]: {{< relref "/publications/direct-fe2-failure-prediction" >}}
[regularisation]: {{< relref "/publications/direct-fe2-regularisation" >}}
[thesis]: {{< relref "/publications/direct-fe2-fused-filament-fabrication-thesis" >}}
[voids]: {{< relref "/publications/direct-fe2-analysis-of-printed-voids" >}}
[guprs]: https://www.griffith.edu.au/research-study/scholarships/guprs
[guiprs]: https://www.griffith.edu.au/research-study/scholarships/guiprs
[zia]: https://experts.griffith.edu.au/6935-zia-javanbakht/about
[wayne]: https://experts.griffith.edu.au/7400-wayne-hall
