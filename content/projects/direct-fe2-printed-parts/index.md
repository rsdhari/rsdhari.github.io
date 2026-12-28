---
title: Predicting failure in 3D-printed parts with Direct FE²
date: 2025-04-25
summary: How the orientation of printed roads, the regions between them and the treatment of damage affect failure predictions for fused-filament fabricated parts.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: raster-to-model.png
  focal_point: Top
  preview_only: true
---

A part made by fused-filament fabrication can fail through its printed roads or along the interfaces between them. Which path it takes depends in part on the angle between the roads and the load. This project used Direct FE² to investigate how much of that printed microstructure a model needs to capture to predict where failure starts and how it spreads.

## From microscope images to a structural model

Microscope images of printed PLA distinguished the deposited roads, or rasters, from the regions between them. The research team built representative volume elements from those images ([Figure 1](#figure-1)) and coupled them to a structural model in Abaqus. This let damage within or between rasters affect the response of the whole specimen. Experiments on tensile specimens printed at different raster angles and on re-entrant honeycombs loaded in compression provided a benchmark.

{{< project-figure number="1" src="raster-to-model.png" alt="Microscope images, binary segmentations and finite element meshes for 0° and 90° raster orientations." caption="Microscope images (left) were segmented (centre) to build representative volume elements (right) for 0° and 90° rasters." source="/publications/direct-fe2-failure-prediction" credit="Dhari et al. (2024), Figure 3" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## What the studies found

- **Raster angle changed the fracture path.** The tensile study identified a transition between failure within and between printed rasters ([Figure 2](#figure-2)). Direct FE² showed where damage developed at the raster scale, although final strain predictions had large errors at intermediate angles.
- **Explicit voids revealed local stress concentrations.** In the preliminary study of specimens with deliberately introduced voids, Direct FE² resolved the local stress field but underestimated the initial stiffness of the porous specimens.
- **Regularisation affected both stability and the predicted fracture mechanism.** In tests on double-notched specimens, regularisation delayed premature numerical failure. Viscous and fracture-energy methods performed differently depending on raster angle and ductility. A calibrated combination gave the closest overall agreement with the experiments in that study.

{{< project-figure number="2" src="fracture-comparison.png" alt="Seven raster angles compared across conventional finite element simulations, Direct FE² constituent-scale failure predictions and photographs of fractured tensile specimens." caption="Fracture patterns across seven raster angles, from conventional finite element simulations (top), Direct FE² (middle) and tensile tests (bottom)." source="/publications/direct-fe2-failure-prediction" credit="Dhari et al. (2024), Figure 7" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Supervision and funding

This project was completed as part of Rahul Singh Dhari’s PhD at Griffith University under the supervision of Dr Zia Javanbakht and Associate Professor Wayne Hall. The doctoral research was supported by the [Griffith University Postgraduate Research Scholarship][guprs] (GUPRS) and the [Griffith University International Postgraduate Research Scholarship][guiprs] (GUIPRS).

## Related publications

- Dhari et al. (2024). [Direct FE² failure prediction of fused-filament fabricated parts][failure]. *Engineering Failure Analysis*.
- Dhari et al. (2025). [Regularisation in Direct FE² multiscale modelling of fused-filament fabricated parts][regularisation]. *Composite Structures*.
- Dhari (2025). [Direct FE² failure modelling of fused-filament fabricated structures][thesis]. PhD thesis, Griffith University.
- Dhari et al. (2026). [Direct FE² analysis of additively manufactured parts with voids][voids]. *Materials Today: Proceedings*.

[failure]: {{< relref "/publications/direct-fe2-failure-prediction" >}}
[regularisation]: {{< relref "/publications/direct-fe2-regularisation" >}}
[thesis]: {{< relref "/publications/direct-fe2-fused-filament-fabrication-thesis" >}}
[voids]: {{< relref "/publications/direct-fe2-analysis-of-printed-voids" >}}
[guprs]: https://www.griffith.edu.au/research-study/scholarships/guprs
[guiprs]: https://www.griffith.edu.au/research-study/scholarships/guiprs
