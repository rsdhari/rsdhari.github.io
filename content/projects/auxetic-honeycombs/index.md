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

## Introduction

Re-entrant honeycombs can contract sideways under compression, but they do not collapse in the same way under every loading direction. Measuring force and displacement alone can make it difficult to tell which changes in the response come from local yielding or densification. This project traced collapse from the first [plastic hinges][inclined] in the cell walls ([Figure 1](#figure-1)) to the overall force response, then asked whether a classifier could identify the same mechanisms from simulation images.

{{< project-figure number="1" src="plastic-hinge-tracing.png" alt="Three panels show isolated plastic hinges, the honeycomb stress field and dashed lines tracing an X-shaped collapse path." caption="Plastic hinge tracing isolates yielding regions, overlays them on the stress field and connects them to identify a collapse path." source="/publications/inclined-loading-of-auxetic-honeycombs" credit="Dhari et al. (2021), Figure 3" >}}

## Methods

The first two papers modelled re-entrant honeycombs made of quenched-and-tempered AISI 1045 steel using an elastoplastic law with isotropic hardening. The [*Materials Letters* study][mechanism] compared the stages of collapse under aligned and inclined compression. The *Composite Structures* study then introduced plastic hinge tracing to map the local collapse paths ([Figure 2](#figure-2)) and relate them to the force response and energy absorption. The first machine-learning paper used K-means clustering to label simulation images and trained a [logistic regression model][classification] to classify the modes. The [final machine-learning paper][representation] revisited the classification workflow to examine how image thresholds, spatial features and labelling choices affected the patterns available to the classifier.

The bimodularity study tested honeycombs printed in polylactic acid (PLA) in compression. It compared [four constitutive models][plasticity] that paired either a common elastic modulus or separate tensile and compressive moduli with either elastoplastic hardening or perfect plasticity. The hardening models used the von Mises yield criterion with isotropic hardening.

{{< project-figure number="2" src="identified-deformation-modes.png" alt="Six honeycomb deformation modes shown as stress contours with traced collapse paths." caption="Six deformation modes identified across aligned and inclined compression of the re-entrant honeycomb." source="/publications/inclined-loading-of-auxetic-honeycombs" credit="Dhari et al. (2021), Figure 9" >}}

## Findings and contribution

The first two studies showed that inclined loading introduced an extra stage of repeated local yielding and densification. Plastic hinge tracing linked that stage to changes in the global force response and a later peak in energy absorption efficiency. The classifier distinguished four of the six modes studied. The PLA compression tests ([Figure 3](#figure-3)) showed that models could predict similar collapse patterns while differing in their force and energy predictions. The final audit showed why the choice of image representation matters when distinguishing deformation mechanisms that look alike.

{{< project-figure number="3" src="compression-test.png" alt="A printed re-entrant honeycomb mounted between two platens in an Instron testing machine." caption="A printed PLA honeycomb mounted for compression testing." source="/publications/plasticity-and-bimodularity-in-printed-honeycombs" credit="Dhari (2026), Figure 4" license="https://creativecommons.org/licenses/by/4.0/" license_name="CC BY 4.0" >}}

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
