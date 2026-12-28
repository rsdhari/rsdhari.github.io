---
title: Phase connectivity in tungsten carbide–cobalt hardmetals
date: 2026-09-30
summary: How the arrangement of carbide and cobalt changes load transfer and residual stresses at a given phase fraction.
reading_time: false
show_breadcrumb: true
share: false
image:
  filename: carbide-connectivity.png
  preview_only: true
---

## Motivation and aim

Two tungsten carbide–cobalt (WC–Co) hardmetals can have the same cobalt content and still respond differently if their carbide grains form different networks. Phase fraction alone cannot tell us which paths carry load or where stresses will concentrate during cooling. This project asked how phase connectivity affects static loading and residual thermal stresses in hardmetals, and whether the same principle could be used to design printed structures made from two materials.

## Methods

The studies used Voronoi-based representative volumes to vary carbide contacts at fixed phase fractions ([Figure 1](#figure-1)). Finite element simulations compared the effective static response and the residual stresses generated during cooling by thermal expansion mismatch. The thermal study compared carbide contiguity with the cobalt binder mean free path as descriptors of the computed stresses. The printed bi-material study applied the same connectivity principle to structures made from stiff PLA and compliant TPU and compared designs in simulated compression.

{{< project-figure number="1" src="carbide-connectivity.png" alt="Three modelled WC–Co microstructures with different amounts of contact between carbide grains at the same cobalt content." caption="Three representative volumes at the same cobalt content, spanning cobalt-matrix, hybrid and carbide-matrix arrangements." source="/publications/wc-co-phase-connectivity-and-thermal-stresses" credit="Dhari et al. (2027), Figure 1" license="https://creativecommons.org/licenses/by-nc/4.0/" license_name="CC BY-NC 4.0" >}}

## Findings and contribution

The static study showed that effective stiffness and plastic response depended on whether load travelled mainly through the carbide skeleton or the cobalt binder. The thermal study found that carbide contiguity tracked stress partitioning more closely than the binder mean free path, with compressive pathways along carbide contacts and tensile hotspots in confined cobalt regions. The printed bi-material study turned that insight into a design variable ([Figure 2](#figure-2)). At a given phase fraction, more continuous PLA paths increased the predicted compressive stiffness and nominal stress. Across the three papers, phase connectivity explained differences in response that material fractions alone could not capture.

{{< project-figure number="2" src="hardmetal-to-bimaterial.png" alt="Diagram mapping carbide grains and cobalt binder to stiff PLA and compliant TPU in a two-material design." caption="The hardmetal microstructure inspired a two-material design in which PLA and TPU took the roles of the hard and soft phases." source="/publications/phase-connectivity-in-printed-bimaterials" credit="Dhari and Davies (2026), Figure 1" license="https://creativecommons.org/licenses/by-nc/4.0/" license_name="CC BY-NC 4.0" >}}

## Funding

The WC–Co modelling studies received financial support from the Resources Technology and Critical Minerals Trailblazer, the Commonwealth Government, Curtin University and AB Sandvik Coromant through the Trailblazer Universities Program. The studies used the Nectar Research Cloud, supported by the Australian Research Data Commons (ARDC) through NCRIS funding.

## Related publications

- [Phase connectivity and residual thermal stresses in WC–Co cemented carbides][thermal]
- [Compressive behaviour of hardmetals-inspired phase connectivity-tunable bi-material structures][printed]
- [Homogenised static loading response of WC–Co composites][static]

[thermal]: {{< relref "/publications/wc-co-phase-connectivity-and-thermal-stresses" >}}
[printed]: {{< relref "/publications/phase-connectivity-in-printed-bimaterials" >}}
[static]: {{< relref "/publications/wc-co-hybrid-microstructure-modelling" >}}
