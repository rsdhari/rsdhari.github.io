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

## Introduction

Two tungsten carbide–cobalt (WC–Co) hardmetals can have the same cobalt content and still respond differently if their carbide grains form different networks. Conventional models represent two limiting cases, with either a connected carbide skeleton or isolated carbide grains in a continuous cobalt binder. Micrographs show that both arrangements can occur within the same material. The project introduced a [hybrid method][static] that represents both arrangements in a single synthetic microstructure. This made it possible to study how carbide connectivity affects load transfer and residual stresses at a fixed cobalt content, and to test the same principle in printed bi-material structures.

## Methods

The hybrid method starts with a Voronoi tessellation. In the cobalt-matrix construction, the cell edges are offset to leave cobalt between carbide grains. In the carbide-matrix construction, each cell is split into carbide and cobalt regions so that neighbouring carbide regions can meet. A division parameter, β, sets the fraction of randomly selected cells that use the carbide-matrix construction. The remaining cells use the cobalt-matrix construction. Increasing β raises carbide contiguity without changing the target phase fractions ([Figure 1](#figure-1)).

{{< project-figure number="1" src="carbide-connectivity.png" alt="Three modelled WC–Co microstructures with different amounts of contact between carbide grains at the same cobalt content." caption="Three representative volumes at the same cobalt content, spanning cobalt-matrix, hybrid and carbide-matrix arrangements." source="/publications/wc-co-phase-connectivity-and-thermal-stresses" credit="Dhari et al. (2027), Figure 1" license="https://creativecommons.org/licenses/by-nc/4.0/" license_name="CC BY-NC 4.0" >}}

The [static compression study][static] compared the two limiting cases and the hybrid model, checking the carbide-matrix predictions against published data. Both this study and the [thermal stress study][thermal] assigned temperature-dependent elastoplastic properties to the WC grains and cobalt binder, with von Mises yielding and isotropic hardening in both phases. The thermal simulations also accounted for the difference in thermal expansion between the phases and compared carbide contiguity with cobalt binder mean free path as descriptors of the stresses generated during cooling. The [printed bi-material study][printed] applied the connectivity principle to stiff polylactic acid (PLA) and compliant thermoplastic polyurethane (TPU) ([Figure 2](#figure-2)). PLA was modelled with von Mises plasticity and isotropic hardening, and TPU with a Yeoh hyperelastic model.

{{< project-figure number="2" src="hardmetal-to-bimaterial.png" alt="Diagram mapping carbide grains and cobalt binder to stiff PLA and compliant TPU in a two-material design." caption="The hardmetal microstructure inspired a two-material design in which PLA and TPU took the roles of the hard and soft phases." source="/publications/phase-connectivity-in-printed-bimaterials" credit="Dhari and Davies (2026), Figure 1" license="https://creativecommons.org/licenses/by-nc/4.0/" license_name="CC BY-NC 4.0" >}}

## Findings and contribution

The static study showed that effective stiffness and plastic response depended on whether load travelled mainly through the carbide skeleton or the cobalt binder. The thermal study found that carbide contiguity tracked stress partitioning more closely than the binder mean free path ([Figure 3](#figure-3)), with compressive pathways along carbide contacts and tensile hotspots in confined cobalt regions. The printed bi-material study turned that insight into a design variable. At a given phase fraction, more [continuous PLA paths][printed] increased the predicted compressive stiffness and nominal stress. Across the three papers, phase connectivity explained differences in response that material fractions alone could not capture. The phase-connectivity principle behind the [hybrid WC–Co model][static] and the [printed bi-material study][printed] served as a conceptual starting point for a [2027 study of particle agglomeration in lithium-ion battery electrodes](https://doi.org/10.1016/j.electacta.2026.150693). The electrode study varied contacts between active-material particles on a fixed Voronoi tessellation to examine how agglomeration affected ion transport and discharge performance.

{{< project-figure number="3" src="rts-contiguity-mean-free-path.png" alt="Two contour maps of phase-averaged residual thermal stress against cobalt mean free path and WC contiguity. WC stress is compressive on the left, and cobalt stress is tensile on the right." caption="Contiguity–RTS maps showing how cobalt mean free path and WC contiguity relate to residual thermal stress in WC (left) and Co (right). Symbols mark the sampled combinations. Filled contours show stress interpolated within the convex hull of the sampled values. The overlaid curves trace each binder content as the division parameter varies." source="/publications/wc-co-phase-connectivity-and-thermal-stresses" credit="Dhari, Lattemann and Davies (2027), Figure 13" license="https://creativecommons.org/licenses/by-nc/4.0/" license_name="CC BY-NC 4.0" >}}

## Funding

The WC–Co modelling studies received financial support from the Resources Technology and Critical Minerals Trailblazer, the Commonwealth Government, Curtin University and AB Sandvik Coromant through the Trailblazer Universities Program. The studies used the Nectar Research Cloud, supported by the Australian Research Data Commons (ARDC) through NCRIS funding.

## Related publications

- [Phase connectivity and residual thermal stresses in WC–Co cemented carbides][thermal]
- [Compressive behaviour of hardmetals-inspired phase connectivity-tunable bi-material structures][printed]
- [Homogenised static loading response of WC–Co composites][static]

[thermal]: {{< relref "/publications/wc-co-phase-connectivity-and-thermal-stresses" >}}
[printed]: {{< relref "/publications/phase-connectivity-in-printed-bimaterials" >}}
[static]: {{< relref "/publications/wc-co-hybrid-microstructure-modelling" >}}
