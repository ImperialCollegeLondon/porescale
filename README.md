<!-- Scientific gallery: crops of this repository's original project figures. Each tile links directly to its software. -->

<p align="center">
<a href="https://github.com/ImperialCollegeLondon/pnextract"><img src="readme_resources/gallery/pnextract-micro-ct-sample.png" width="13.875%" alt="pnextract — Micro-CT sample"></a><a href="https://github.com/ImperialCollegeLondon/porefoam"><img src="readme_resources/gallery/porefoam-berea-two-phase-distribution.png" width="17.780%" alt="Porefoam2f — Berea two-phase distribution"></a><a href="https://github.com/ImperialCollegeLondon/PoreCurvature"><img src="readme_resources/gallery/porecurvature-interfacial-curvature-surface.png" width="12.614%" alt="PoreCurvature — Interfacial curvature surface"></a><a href="https://github.com/ImperialCollegeLondon/Pore-Network-Modeling-of-Polymer-Flows"><img src="readme_resources/gallery/pore-network-modeling-of-polymer-flows-polymer-flow-network-model.png" width="14.296%" alt="Pore-Network-Modeling-of-Polymer-Flows — Polymer-flow network model"></a><a href="https://github.com/ImperialCollegeLondon/poreFoam-singlePhase"><img src="readme_resources/gallery/porefoam-singlephase-single-phase-pathways.png" width="13.515%" alt="Porefoam1f — Single-phase pathways"></a><a href="https://github.com/ImperialCollegeLondon/DDIM"><img src="readme_resources/gallery/ddim-two-generated-multiphase-samples.png" width="27.871%" alt="DDIM — Two generated multiphase samples"></a><br>
<a href="https://github.com/ImperialCollegeLondon/OstRipening"><img src="readme_resources/gallery/ostripening-pore-network-for-ostwald-ripening.png" width="22.885%" alt="OstRipening — Pore network for Ostwald ripening"></a><a href="https://github.com/ImperialCollegeLondon/ContactAngle"><img src="readme_resources/gallery/contactangle-pore-scale-contact-angle-geometry.png" width="12.734%" alt="ContactAngle — Pore-scale contact angle geometry"></a><a href="https://github.com/ImperialCollegeLondon/pnflow"><img src="readme_resources/gallery/pnflow-network-flow-simulation.png" width="15.017%" alt="pnflow — Network-flow simulation"></a><a href="https://github.com/ImperialCollegeLondon/PoreCurvature"><img src="readme_resources/gallery/porecurvature-phase-surface-and-fluid-interfaces.png" width="18.320%" alt="PoreCurvature — Phase surface and fluid interfaces"></a><a href="https://github.com/ImperialCollegeLondon/ReactiveTransportAnalyser"><img src="readme_resources/gallery/reactivetransportanalyser-reacting-pore-structure-and-image-slice.png" width="16.819%" alt="ReactiveTransportAnalyser — Reacting pore structure and image slice"></a><a href="https://github.com/ImperialCollegeLondon/poreFoam-singlePhase"><img src="readme_resources/gallery/porefoam-singlephase-resolved-rock-structure.png" width="14.176%" alt="Porefoam1f — Resolved rock structure"></a><br>
<a href="https://github.com/ImperialCollegeLondon/poreOccupancyAnalysis"><img src="readme_resources/gallery/poreoccupancyanalysis-two-pore-occupancy-volumes.png" width="9.731%" alt="PoreXtractor — Two pore occupancy volumes"></a><a href="https://github.com/ImperialCollegeLondon/GGIECN"><img src="readme_resources/gallery/ggiecn-micro-ct-image-for-three-phase-segmentation.png" width="9.671%" alt="GGIECN — Micro-CT image for three-phase segmentation"></a><a href="https://github.com/ImperialCollegeLondon/poreFoam-singlePhase"><img src="readme_resources/gallery/porefoam-singlephase-single-phase-simulation-volume.png" width="14.716%" alt="Porefoam1f — Single-phase simulation volume"></a><a href="https://github.com/ImperialCollegeLondon/pnextract"><img src="readme_resources/gallery/pnextract-extracted-pore-network-with-detail-inset.png" width="18.681%" alt="pnextract — Extracted pore network with detail inset"></a><a href="https://github.com/ImperialCollegeLondon/porefoam"><img src="readme_resources/gallery/porefoam-lv60a-two-phase-distribution.png" width="17.359%" alt="Porefoam2f — LV60A two-phase distribution"></a><a href="https://github.com/ImperialCollegeLondon/DDIM"><img src="readme_resources/gallery/ddim-fluid-phase-1-from-the-ddim-project-illustration.png" width="13.935%" alt="DDIM — Fluid phase 1 from the DDIM project illustration"></a><a href="https://github.com/ImperialCollegeLondon/SAMamba-3D"><img src="readme_resources/gallery/samamba-3d-final-multiphase-image-segmentation.png" width="15.857%" alt="SAMamba-3D — Final multiphase image segmentation"></a>
</p>

# Pore-Scale Modelling and Imaging

The [Pore-Scale Modelling and Imaging Group at Imperial College London](https://www.imperial.ac.uk/earth-science/research/research-groups/pore-scale-modelling/) develops software to study how fluids move through porous materials. Three-dimensional X-ray images reveal the geometry of individual pores and which fluids occupy them. The group's tools connect those observations with models of flow through rock.

Use the [simulation codes](#simulation) to calculate flow on a pore network or directly in a 3D image. The [AI tools](#ai) segment or generate pore-scale images. For a laboratory dataset, the [experimental analysis tools](#experimental-data-analysis) extract networks, measure contact angles and quantify fluid occupancy.

### Built in the open

This directory brings together software developed under the supervision of [Professor Martin Blunt](https://www.imperial.ac.uk/people/m.blunt) and [Dr Branko Bijeljic](https://www.imperial.ac.uk/people/b.bijeljic). Each project has its own repository. **New to pore-scale analysis?** If you have a segmented micro-CT image, start with [pnextract](https://github.com/ImperialCollegeLondon/pnextract) to identify its pores and throats.

### Built to extend

The network files written by [pnextract](https://github.com/ImperialCollegeLondon/pnextract) can be passed to [pnflow](https://github.com/ImperialCollegeLondon/pnflow) to simulate fluid flow. To work with several modules, use the [developer guide](#pore-scale-modules-for-code-developers) to select the relevant Git submodules, then follow the [build and test instructions](#build-and-test).

## Research support

*Looking for the right tool for your experiment, or the paper to cite for a method?*

The individual project repositories document their methods and references. For questions about this software directory, contact [Linqi Zhu](mailto:linqi.zhu@imperial.ac.uk) or visit the [Imperial research group](https://www.imperial.ac.uk/earth-science/research/research-groups/pore-scale-modelling/).

## Featured projects

**[Open the interactive project directory](https://imperialcollegelondon.github.io/porescale/projects.html)** to search all 20 projects, filter by type or language, or sort the results. [Download an offline copy](docs/projects.html?raw=1).

<p>
<a href="https://github.com/ImperialCollegeLondon/pnflow"><picture><source media="(prefers-color-scheme: dark)" srcset="readme_resources/featured/pnflow-dark.svg"><img src="readme_resources/featured/pnflow-light.svg" width="398" alt="pnflow: Network flow simulation"></picture></a> <a href="https://github.com/ImperialCollegeLondon/porefoam"><picture><source media="(prefers-color-scheme: dark)" srcset="readme_resources/featured/porefoam-dark.svg"><img src="readme_resources/featured/porefoam-light.svg" width="398" alt="Porefoam2f: Direct simulation of two-phase flow"></picture></a>
</p>

<p>
<a href="https://github.com/ImperialCollegeLondon/GGIECN"><picture><source media="(prefers-color-scheme: dark)" srcset="readme_resources/featured/GGIECN-dark.svg"><img src="readme_resources/featured/GGIECN-light.svg" width="398" alt="GGIECN: Neural network for image segmentation"></picture></a> <a href="https://github.com/ImperialCollegeLondon/DDIM"><picture><source media="(prefers-color-scheme: dark)" srcset="readme_resources/featured/DDIM-dark.svg"><img src="readme_resources/featured/DDIM-light.svg" width="398" alt="DDIM: Diffusion model for multiphase images"></picture></a>
</p>

<p>
<a href="https://github.com/ImperialCollegeLondon/pnextract"><picture><source media="(prefers-color-scheme: dark)" srcset="readme_resources/featured/pnextract-dark.svg"><img src="readme_resources/featured/pnextract-light.svg" width="398" alt="pnextract: Pore network extraction from micro-CT"></picture></a> <a href="https://github.com/ImperialCollegeLondon/poreOccupancyAnalysis"><picture><source media="(prefers-color-scheme: dark)" srcset="readme_resources/featured/poreOccupancyAnalysis-dark.svg"><img src="readme_resources/featured/poreOccupancyAnalysis-light.svg" width="398" alt="PoreXtractor: Fluid occupancy in pores and throats"></picture></a>
</p>

## Software by research task

| Research task | Code repositories |
| :--- | :--- |
| **[Simulation](#simulation)**<br>8 projects | Predict flow and displacement from individual pores to reservoirs.<br>[pnflow](https://github.com/ImperialCollegeLondon/pnflow) · [Porefoam1f](https://github.com/ImperialCollegeLondon/poreFoam-singlePhase) · [Porefoam2f](https://github.com/ImperialCollegeLondon/porefoam) · [OstRipening](https://github.com/ImperialCollegeLondon/OstRipening)<br>[Polymer network flow](https://github.com/ImperialCollegeLondon/Pore-Network-Modeling-of-Polymer-Flows) · [FFTHM](https://github.com/ImperialCollegeLondon/FFTHM) · [Analytical 1D flow](https://github.com/ImperialCollegeLondon/Analytical-1D-solutions-for-three-phase-flow) · [CO₂ flow](https://github.com/ImperialCollegeLondon/three-phase-flow-co2) |
| **[AI](#ai)**<br>4 projects | Segment 3D images with trained models or generate new pore structures.<br>[GGIECN](https://github.com/ImperialCollegeLondon/GGIECN) · [SAMamba-3D](https://github.com/ImperialCollegeLondon/SAMamba-3D) · [IPWGAN](https://github.com/ImperialCollegeLondon/IPWGAN) · [DDIM](https://github.com/ImperialCollegeLondon/DDIM) |
| **[Experimental data analysis](#experimental-data-analysis)**<br>8 projects | Extract networks and measure fluid occupancy, wettability and flow properties.<br>[pnextract](https://github.com/ImperialCollegeLondon/pnextract) · [PoreXtractor](https://github.com/ImperialCollegeLondon/poreOccupancyAnalysis) · [ContactAngle](https://github.com/ImperialCollegeLondon/ContactAngle) · [PoreCurvature](https://github.com/ImperialCollegeLondon/PoreCurvature)<br>[Reactive transport](https://github.com/ImperialCollegeLondon/ReactiveTransportAnalyser) · [relPermCorrection](https://github.com/ImperialCollegeLondon/relPermCorrection) · [TangentPcFit](https://github.com/ImperialCollegeLondon/TangentPcFit) · [APSIA](https://github.com/ImperialCollegeLondon/APSIA) (release pending) |

### Simulation

- **[pnflow](https://github.com/ImperialCollegeLondon/pnflow)** — Simulate fluid flow on a pore network extracted from a 3D image. [Animation](readme_resources/pnflow.gif)
- **[Porefoam1f](https://github.com/ImperialCollegeLondon/poreFoam-singlePhase)** — Solve single-phase flow directly on a 3D image of the pore space with OpenFOAM. [Figure](readme_resources/Porefoam1f.png)
- **[Porefoam2f](https://github.com/ImperialCollegeLondon/porefoam)** — Solve incompressible two-phase flow directly on a 3D pore image with OpenFOAM. [Figure](readme_resources/Porefoam2f.jpg)
- **[OstRipening](https://github.com/ImperialCollegeLondon/OstRipening)** — Model Ostwald ripening in a pore network. [Animation](readme_resources/OstRipening.gif)
- **[Pore-Network-Modeling-of-Polymer-Flows](https://github.com/ImperialCollegeLondon/Pore-Network-Modeling-of-Polymer-Flows)** — Model non-Newtonian polymer flow in a pore network. [Figure](readme_resources/Polymer.jpg)
- **[FFTHM](https://github.com/ImperialCollegeLondon/FFTHM)** — Model relative permeability, trapping and hysteresis at reservoir scale with OPM Flow. [Figure](readme_resources/FFTHM.png)
- **[Analytical-1D-solutions-for-three-phase-flow](https://github.com/ImperialCollegeLondon/Analytical-1D-solutions-for-three-phase-flow)** — Predict gas–oil–water saturation paths with one-dimensional Riemann solutions and compare them with finite-volume simulations. [Figure](https://raw.githubusercontent.com/ImperialCollegeLondon/Analytical-1D-solutions-for-three-phase-flow/main/weakly_water_wet/02_analytical_ternary_path.png)
- **[three-phase-flow-co2](https://github.com/ImperialCollegeLondon/three-phase-flow-co2)** — Study immiscible and near-miscible CO₂–oil–water displacement with analytical waves, finite differences and ECLIPSE 100 inputs. Developed by Oranan Ariyarit under the guidance of Professor Martin J. Blunt. [Figure](readme_resources/three-phase-flow-co2.jpg)

### AI

- **[GGIECN](https://github.com/ImperialCollegeLondon/GGIECN)** — Segment pore-scale images using a trained neural network and grayscale gradients. [Figure](readme_resources/GGIECN.png)
- **[SAMamba-3D](https://github.com/ImperialCollegeLondon/SAMamba-3D)** — Segment multiphase 3D micro-CT images voxel by voxel. [Figure](readme_resources/SAMamba-3D.png)
- **[IPWGAN](https://github.com/ImperialCollegeLondon/IPWGAN)** — Generate heterogeneous pore structures with a Wasserstein generative adversarial network. [Figure](readme_resources/IPWGAN.jpg)
- **[DDIM](https://github.com/ImperialCollegeLondon/DDIM)** — Generate three-dimensional multiphase images with a diffusion model. [Figure](readme_resources/DDIM.png)

### Experimental data analysis

- **[pnextract](https://github.com/ImperialCollegeLondon/pnextract)** — Extract a pore network from a 3D micro-CT image for subsequent flow modelling. [Figure](readme_resources/pnextract.png)
- **[PoreXtractor](https://github.com/ImperialCollegeLondon/poreOccupancyAnalysis)** — Measure which fluids occupy the pores and throats in 3D micro-CT images. [Figure](readme_resources/poreXtractor.jpeg)
- **[ContactAngle](https://github.com/ImperialCollegeLondon/ContactAngle)** — Measure contact angle, interfacial curvature and surface roughness in 3D images. [Figure](readme_resources/ContactAngle.png)
- **[PoreCurvature](https://github.com/ImperialCollegeLondon/PoreCurvature)** — Estimate fluid–fluid interfacial curvature from a segmented 3D image or an extracted interface mesh. [Figure](readme_resources/PoreCurvature.jpg)
- **[ReactiveTransportAnalyser](https://github.com/ImperialCollegeLondon/ReactiveTransportAnalyser)** — Align simulated flow fields with time-series images to analyse pore exposure and changes in mineral distribution. [Figure](readme_resources/ReactiveTransportAnalyser.png)
- **[relPermCorrection](https://github.com/ImperialCollegeLondon/relPermCorrection)** — Correct steady-state relative permeability measurements for nonuniform saturation along the flow direction. [Figure](readme_resources/relPermCorrection.jpg)
- **[TangentPcFit](https://github.com/ImperialCollegeLondon/TangentPcFit)** — Fit a capillary pressure model to experimental data across wettability conditions. [Figure](readme_resources/TangentPcFit.png)
- **[APSIA](https://github.com/ImperialCollegeLondon/APSIA)** — Process pore-scale images and calculate batch measurements in Avizo. Public code release is planned after publication of the associated paper. [Figure](readme_resources/APSIA.svg)

<details>
<summary>Why pore-scale modelling?</summary>

Flow in porous media is ubiquitous in natural and manufactured settings, from rainfall falling on soil and transpiration in plants, to filling a baby’s nappy and fluid exchange in electrochemical devices, such as electrolysers and fuel cells. Underground, most of the world’s fresh water is held in porous rock and soil, while deeper formations may contain oil and gas; otherwise the pore space is filled with salty water which can be displaced to store carbon dioxide or hydrogen.

The design and management of flow processes in porous media require accurate tools for analysis and modelling. The advent of micron-resolution three-dimensional X-ray imaging has allowed us to image the pore space and the fluids within it. However, how do we make sense of images that often contain 10s of billions of voxels?
This challenge is met through pore-scale modelling.

</details>

---

## Pore-scale modules for code developers

This repository serves as developer guide for integrating different git 
codes/submodules linked here and contains no code of its own. 


The script [setup_from_scratch.sh](setup_from_scratch.sh) can be used to 
regenerate this repository from scratch. 

You need to 
[set up a ssh key](https://docs.github.com/en/github/authenticating-to-github/connecting-to-github-with-ssh) 
and add it to your Github account for the instructions here to work. 
Otherwise you can modify the git commands and replace the all the `git:` addresses 
with corresponding `https:` addresses, if you do not want to push your changes back 
to Github.


 ----------------------------------------------------------------

### See [doc](doc) folder and doc and README files in each modules directory for further details

 ----------------------------------------------------------------


### Cloning codes

----------------------------------------------------------------

To **clone all the modules at once**, which can be time-consuming to compile, run:

`git clone --recurse-submodules git@github.com:ImperialCollegeLondon/porescale.git`


----------------------------------------------------------------

To cherry-pick the submodules, first **clone this repository:**

`git clone git@github.com:ImperialCollegeLondon/porescale.git`

or 

`git clone https://github.com/ImperialCollegeLondon/porescale.git`

and then **update the common modules:**

`git submodule update --init  src/script src/include pkgs/zlib pkgs/libtiff src/libvoxel`

Finally to get other codes run any combination of the following commands.



Pore-network model, **pnextract and pnflow:**

`git submodule update --init  pkgs/hypre src/pnm`



**Contact angle code:**

`git submodule update --init  pkgs/foamx4m src/ContAngle`



**Porefoam two-phase** flow solver:

`git submodule update --init  pkgs/foamx4m src/porefoam2f`



**Porefoam single-phase** flow solver:

`git submodule update --init  pkgs/foamx4m src/porefoam1f`


----------------------------------------------------------------

### Create from scratch

Instead of running the git commands above, you can run the contents of 
[setup_from_scratch.sh](setup_from_scratch.sh), to generate this 
repository from scratch.


----------------------------------------------------------------

### Build and test

Compilation requires gnu and cmake and a c++ compiler.  Compilation of porefoam and ContactAngle codes additionally requires libscotch-dev and openmpi-dev, in Ubuntu Linux.

Once you have the prerequisites installed, to compile the codes, run `make`, or `make -j` for parallel build. 

To test the compilation run `make test`.


----------------------------------------------------------------

### Contact and References ###

For contacts and references, please visit the individual modules or explore our research group's [Pore-Scale Modelling page](https://www.imperial.ac.uk/earth-science/research/research-groups/pore-scale-modelling).

Alternatively, contact **Linqi Zhu**:
- Email: linqi.zhu@imperial.ac.uk
