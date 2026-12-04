# Pore-Scale Modelling and Imaging

<a name="built-in-the-open"></a>

At [Imperial College London](https://www.imperial.ac.uk/earth-science/research/research-groups/pore-scale-modelling/), we use three-dimensional X-ray images and flow models to study how fluids move through the pores in rock. This collection brings together software developed under the supervision of [Professor Martin Blunt](https://www.imperial.ac.uk/people/m.blunt) and [Dr Branko Bijeljic](https://www.imperial.ac.uk/people/b.bijeljic).

<table>
  <thead>
    <tr>
      <th width="33%"><a href="#simulation">Simulation</a></th>
      <th width="33%"><a href="#ai">AI</a></th>
      <th width="33%"><a href="#experimental-data-analysis">Experimental data analysis</a></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="https://github.com/ImperialCollegeLondon/pnflow"><picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/demos/pnflow.png"><img src="docs/assets/demos/pnflow.gif" width="320" alt="pnflow simulation of fluid displacement in a pore network"></picture></a></td>
      <td><a href="https://github.com/ImperialCollegeLondon/GGIECN"><picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/demos/ggiecn.png"><img src="docs/assets/demos/ggiecn.gif" width="320" alt="Panels from the GGIECN figure showing a micro-CT image and its segmentation"></picture></a></td>
      <td><a href="https://github.com/ImperialCollegeLondon/pnextract"><picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/demos/pnextract.png"><img src="docs/assets/demos/pnextract.gif" width="320" alt="Panels from the pnextract figure showing a micro-CT sample and the extracted pore network"></picture></a></td>
    </tr>
    <tr>
      <td><a href="https://github.com/ImperialCollegeLondon/pnflow"><strong>pnflow</strong></a><br>Track water saturation as fluid moves through a pore network.</td>
      <td><a href="https://github.com/ImperialCollegeLondon/GGIECN"><strong>GGIECN</strong></a><br>Segment oil, brine and rock in a micro-CT slice.</td>
      <td><a href="https://github.com/ImperialCollegeLondon/pnextract"><strong>pnextract</strong></a><br>Extract pores and throats from a segmented rock image.</td>
    </tr>
  </tbody>
</table>

[Team website](https://imperialcollegelondon.github.io/porescale/) · [Clone, build and test](#clone-build-and-test)

## Software by research task

<a name="featured-projects"></a>

[Search the project directory](https://imperialcollegelondon.github.io/porescale/projects.html) by research task, language or repository name. [Download an offline copy](docs/projects.html?raw=1).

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

<a name="apsia"></a>

**Awaiting public release.** APSIA processes pore-scale images and calculates batch measurements in Avizo. Public code release is planned after publication of the associated paper. [Figure](readme_resources/APSIA.svg)

<details>
<summary>Why pore-scale modelling?</summary>

<a name="built-to-extend"></a>

Starting with a segmented micro-CT image? Use [pnextract](https://github.com/ImperialCollegeLondon/pnextract) to extract its pores and throats, then pass the network to [pnflow](https://github.com/ImperialCollegeLondon/pnflow) to simulate fluid flow.

Flow in porous media is ubiquitous in natural and manufactured settings, from rainfall falling on soil and transpiration in plants, to filling a baby’s nappy and fluid exchange in electrochemical devices, such as electrolysers and fuel cells. Underground, most of the world’s fresh water is held in porous rock and soil, while deeper formations may contain oil and gas; otherwise the pore space is filled with salty water which can be displaced to store carbon dioxide or hydrogen.

The design and management of flow processes in porous media require accurate tools for analysis and modelling. The advent of micron-resolution three-dimensional X-ray imaging has allowed us to image the pore space and the fluids within it. However, how do we make sense of images that often contain 10s of billions of voxels?
This challenge is met through pore-scale modelling.

</details>

---

<a name="pore-scale-modules-for-code-developers"></a>

## Clone, build and test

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

<a name="see-doc-folder-and-doc-and-readme-files-in-each-modules-directory-for-further-details"></a>

See the [documentation](doc) and each module's README for module-specific instructions.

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

<a name="contact-and-references"></a>
<a name="research-support"></a>

For methods and citations, see each project's repository. For directory questions, contact [Linqi Zhu](mailto:linqi.zhu@imperial.ac.uk) or visit the [research group](https://www.imperial.ac.uk/earth-science/research/research-groups/pore-scale-modelling/).
