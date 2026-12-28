---
title: Deformation of re-entrant auxetic honeycombs
date: 2026-07-27
summary: How loading direction, material response and image representation affect the interpretation of collapse in auxetic honeycombs.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: compression-test.png
  preview_only: true
---

Re-entrant honeycombs can contract sideways when compressed. Their inward-pointing cell walls make this possible, but the way the structure collapses depends on the direction of loading. This project combined simulation and compression testing ([Figure 1](#figure-1)) to follow that collapse from the first local bends in the cell walls to the overall force response, then investigated whether the same mechanisms could be identified automatically.

{{< project-figure number="1" src="compression-test.png" alt="A printed re-entrant honeycomb mounted between two platens in an Instron testing machine." caption="A printed PLA honeycomb mounted for compression testing." source="/publications/plasticity-and-bimodularity-in-printed-honeycombs" credit="Dhari (2026), Figure 4" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Findings

- **Inclined loading introduced a distinct transition.** Simulations showed repeated local yielding and densification during inclined compression. Tracing plastic hinges linked these events to shifts in the global force response and a later peak in energy absorption efficiency.
- **The cell geometry governed the overall collapse pattern.** Four material models reproduced similar deformation patterns in printed PLA honeycombs ([Figure 2](#figure-2)), while their force and energy predictions differed. The conventional elastoplastic model gave the closest estimate for several of the measured quantities.
- **The classification depended on the input.** The initial machine-learning workflow distinguished four of the six deformation modes studied. A follow-up audit showed how image thresholds, spatial features and the way clusters were labelled influenced which modes the classifier could distinguish.

{{< project-figure number="2" src="collapse-patterns.png" alt="Compression test photographs and four simulation predictions at three stages of re-entrant honeycomb collapse." caption="At three stages of compression, the models predicted similar overall collapse patterns despite using different material laws." source="/publications/plasticity-and-bimodularity-in-printed-honeycombs" credit="Dhari (2026), Figure 7" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

## Related publications

- [A framework for visual-mathematical literacy in applied machine learning][representation]
- [Influence of material plasticity and bimodularity on the compressive response of fused-filament fabricated re-entrant honeycombs][plasticity]
- [Automated detection of deformation mechanisms in re-entrant honeycomb auxetics using machine learning][classification]
- [On the inclined static loading of honeycomb re-entrant auxetics][inclined]
- [On the deformation mechanism of re-entrant honeycomb auxetics under inclined static loads][mechanism]

[representation]: {{< relref "/publications/visual-mathematical-literacy-in-engineering-ml" >}}
[plasticity]: {{< relref "/publications/plasticity-and-bimodularity-in-printed-honeycombs" >}}
[classification]: {{< relref "/publications/machine-learning-for-auxetic-deformation" >}}
[inclined]: {{< relref "/publications/inclined-loading-of-auxetic-honeycombs" >}}
[mechanism]: {{< relref "/publications/deformation-mechanisms-in-auxetic-honeycombs" >}}
