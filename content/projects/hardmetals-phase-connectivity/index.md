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

Two tungsten carbide–cobalt (WC–Co) hardmetals can contain the same amount of cobalt yet respond differently if their carbide grains form different networks. This project used Voronoi-based microstructure models to vary how often carbide grains touch at fixed phase fractions ([Figure 1](#figure-1)), then examined how these changes affected static loading and residual stresses after cooling.

{{< project-figure number="1" src="carbide-connectivity.png" alt="Three modelled WC–Co microstructures with different amounts of contact between carbide grains at the same cobalt content." caption="Three representative volumes at the same cobalt content, spanning cobalt-matrix, hybrid and carbide-matrix arrangements." source="/publications/wc-co-phase-connectivity-and-thermal-stresses" credit="Dhari et al. (2027), Figure 1" license="https://creativecommons.org/licenses/by-nc/4.0/" license_name="CC BY-NC 4.0" >}}

## Findings

- **The connected phase carried load differently.** Static simulations showed that effective stiffness and plastic response depended on whether load travelled mainly through the carbide skeleton or through the cobalt binder.
- **Carbide contacts helped explain residual stress.** In the cooling simulations, carbide contiguity tracked stress partitioning more closely than the cobalt binder mean free path. Highly connected carbide networks showed compressive pathways along carbide contacts and tensile hotspots in confined binder regions.
- **The same idea carried over to printed structures.** A study with stiff PLA and compliant TPU used connectivity as a design variable ([Figure 2](#figure-2)). In simulated compression, more continuous PLA paths increased stiffness and nominal stress at a given phase fraction.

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
