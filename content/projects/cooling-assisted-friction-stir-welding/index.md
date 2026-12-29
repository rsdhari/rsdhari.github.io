---
title: Finite element modelling of cooling-assisted friction stir welding
date: 2019-10-04
summary: An Abaqus heat-transfer model for aluminium–copper welds with a moving heat source, trailing cooling and graded weld-zone properties.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: welding-fe-workflow.png
  preview_only: true
---

## Introduction

In friction stir welding, a rotating tool heats and deforms the metals while they remain solid. For an aluminium–copper joint, the two metals conduct heat differently, and a cooling jet behind the tool changes the temperature history. Rahul Singh Dhari developed the [three-dimensional finite element model][welding] to examine how tool heating, trailing cooling and the distribution of copper in the stir zone affect the predicted temperatures.

## Methods

The transient heat-transfer model in Abaqus/Standard represented a butt joint between 6061-T6 aluminium and electrolytic tough-pitch copper ([Figure 1](#figure-1)). The workpieces were meshed with eight-node thermal brick elements (DCC3D8), with a finer mesh near the weld. The analysis followed the plunge, dwell, traverse and cooling stages. The DFLUX subroutine applied heat generated at the tool shoulder, pin side and pin tip, with the heat input accounting for partial sticking and sliding at the tool–workpiece interface. A moving Gaussian heat sink behind the tool represented the cooling jet.

{{< project-figure number="1" src="welding-fe-workflow.png" alt="Abaqus/Standard workflow with USDFLD assigning thermal properties and DFLUX updating the moving heating and cooling fluxes." caption="Finite element workflow linking the weld-zone material model in USDFLD with the moving heat source and cooling sink in DFLUX." source="/publications/cooling-assisted-friction-stir-welding" credit="Patel, Parlikar, Dhari, Mehta and Pandya (2019), Figure 4" >}}

The stir zone was represented as a functionally graded material. Observations of the weld cross-section informed the prescribed distribution of copper in the aluminium matrix. The USDFLD subroutine assigned a local copper volume fraction, which determined the temperature-dependent thermal conductivity, specific heat and density used by the solver. Thermocouple histories from the water-cooled weld experiments were used to check predicted temperatures on both sides of the joint ([Figure 2](#figure-2)).

{{< project-figure number="2" src="welding-thermal-validation.png" alt="Measured and simulated temperature histories on the aluminium retreating side and copper advancing side. Peak temperatures are close, and the simulated curves drop faster after the peak." caption="Measured and predicted temperature histories on the aluminium retreating side (left) and copper advancing side (right) during water-cooled welding." source="/publications/cooling-assisted-friction-stir-welding" credit="Patel, Parlikar, Dhari, Mehta and Pandya (2019), Figure 6" >}}

## Findings and contribution

The model predicted peak temperatures of 657 K on the copper advancing side and 640 K on the aluminium retreating side, each 2 K above the corresponding measurement. After the peak, the simulation cooled faster than the measured weld. During dwell, the model predicted a rising peak temperature and an expanding heated region before the tool began to traverse ([Figure 3](#figure-3)). The model also supported numerical comparisons of water-jet, water-spray and CO₂ cooling under the conditions investigated in the paper.

{{< project-figure number="3" src="welding-dwell-temperature.png" alt="Three simulated temperature contour plots show the heated region expanding from 3 to 10 seconds into the dwell stage." caption="Simulated temperature profiles in kelvin after 3 s (left), 7 s (centre) and 10 s (right) of dwell." source="/publications/cooling-assisted-friction-stir-welding" credit="Patel, Parlikar, Dhari, Mehta and Pandya (2019), Figure 14" >}}

## Related publications

- [Numerical modelling on cooling assisted friction stir welding of dissimilar Al-Cu joint][welding]

[welding]: {{< relref "/publications/cooling-assisted-friction-stir-welding" >}}
