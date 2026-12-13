---
hide:
- navigation
---

# Tianshu Huang / **Open Source Portfolio**

<div style="width: 100%; display: grid; gap: 5px; grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));">
    <img src="/assets/research/red_rover.jpg">
    <img src="/assets/research/abstract_dataloader.png">
    <img src="/assets/research/iq1m.png">
</div>

Since my research interests focus on *nonstandard* problems which are generally difficult for a human to interpret &mdash; and sanity-check, my research philosophy places a strong emphasis on writing modular, auditable code. As domains like radar spectrum and computer systems lie outside of the machine learning mainstream, tackling these problems also requires a substantial engineering investment in novel infrastructure for data collection, processing, and experimentation.

Some particular up-and-coming technologies which I believe in strongly include:

??? success "**Advanced Version Control & Code Review**"

    Research, particularly in academia, traditionally takes a non-collaborative approach to software development where projects involve at most a handful of students. In this setting, simple git and pull request workflows are more than enough.

    AI coding agents change this dynamic completely. If a single researcher or engineer can produce as much code as an entire team, even small groups of researchers need to adopt standards and tooling which are more in line with large, professional, software engineering teams to keep up. Beyond straight-forward measures like static analysis tools, unit tests, CI/CD, and documentation, I believe that even solo researchers should explore advanced review and version control workflows like [stacked pull requests](https://docs.github.com/en/pull-requests/how-tos/stacked-pull-requests) or even [JJ](https://github.com/jj-vcs/jj).

??? success "**Type Annotations & Type Checking**"

    Between the core python language type specification, now-standard static type checking with tools like [pyright](https://github.com/Microsoft/pyright), array annotation with [jaxtyping](https://docs.kidger.site/jaxtyping/), and runtime type checking with [beartype](https://github.com/beartype/beartype), the python [gradual typing](http://scheme2006.cs.uchicago.edu/13-siek.pdf) [playbook](https://peps.python.org/pep-0484/) has just about gotten to the point where it can cover the majority of machine learning use cases.

    - Rigorous adherence to type annotation and type checking best practices eliminates many common classes of bugs, replacing them with `TypeErrors` which are raised at function boundaries.
    - Python's type system also provides a standardized and mechanically-verifiable way of [describing sensor data types](https://wiselabcmu.github.io/abstract-dataloader/types/).


## Active Projects

My current active projects are centered around the [RadarML project](https://radarml.github.io/), which seeks to build a software ecosystem for learning on mmWave radar spectrum.

<div class="grid cards" markdown>

- :material-cube-outline: [`abstract_dataloader`](https://radarml.github.io/abstract-dataloader/)

    [![pypi version](https://img.shields.io/pypi/v/abstract-dataloader.svg)](https://pypi.org/project/abstract-dataloader/)
    [![GitHub](https://img.shields.io/github/license/RadarML/abstract-dataloader)](https://github.com/RadarML/abstract-dataloader)

    abstract interface for composable dataloaders and preprocessing pipelines

- :material-antenna: [`xwr`](https://radarml.github.io/xwr/)

    [![pypi version](https://img.shields.io/pypi/v/xwr.svg)](https://pypi.org/project/xwr/)
    [![GitHub](https://img.shields.io/github/license/RadarML/xwr)](https://github.com/RadarML/xwr)

    python interface for collecting raw time signal data from TI mmWave radars

- :octicons-ai-model-16: [`nrdk`](https://radarml.github.io/nrdk/)

    [![GitHub](https://img.shields.io/github/v/release/RadarML/nrdk)](https://github.com/RadarML/nrdk)
    [![GitHub](https://img.shields.io/github/license/RadarML/nrdk)](https://github.com/RadarML/nrdk)

    the neural radar development kit for deep learning on multimodal radar data

- :material-zip-box-outline: [`iqz`](https://radarml.github.io/iqz/)

    [![pypi version](https://img.shields.io/pypi/v/iqz.svg)](https://pypi.org/project/iqz/)
    [![GitHub](https://img.shields.io/github/license/RadarML/iqz)](https://github.com/RadarML/iqz)

    a simple, fast, and modestly effective (1.5-2.5×) lossless compression codec for I/Q radar data

- :material-source-branch: [`jjh`](https://radarml.github.io/jjh/)

    [![GitHub](https://img.shields.io/github/v/release/RadarML/jjh)](https://github.com/RadarML/jjh)
    [![GitHub](https://img.shields.io/github/license/RadarML/jjh)](https://github.com/RadarML/jjh)

    a tool and workflow for using [jj](https://github.com/jj-vcs/jj) with GitHub.

</div>

## Paper Artifacts

<div class="grid cards" markdown>

- :material-database: [`i/q-1m`](https://radarml.github.io/red-rover/iq1m/)

    ---

    29 hours of radar (time signal), lidar, and camera data

- :fontawesome-solid-hexagon-nodes: [`grt`](https://github.com/wiseLabCMU/grt/)

    ---

    original research code for [GRT (ICCV Oral '25)](https://wiselabcmu.github.io/grt/)

- :material-sprout: [`beanstalk`](https://github.com/arjunr2/beanstalk)

    ---

    instrumentation tooling & data analysis for [Beanstalk (OOPSLA '25)](https://dl.acm.org/doi/10.1145/3720428)

- :dart: [`dart`](https://wiselabcmu.github.io/dart/)

    ---

    standalone jax-based [implementation](https://github.com/wiselabcmu/dart) & [dataset](https://zenodo.org/records/10938617) for [DART (CVPR Oral '24)](https://wiselabcmu.github.io/dart/)

- :material-weather-windy: [`pitot`](https://github.com/WiseLabCMU/pitot)

    ---

    jax-based implementation and dataset for [Pitot (MLSys '25)](https://arxiv.org/abs/2503.06428)

- :material-flask-round-bottom: [`OptimizerAmalgamation`](https://github.com/VITA-Group/OptimizerAmalgamation)

    ---

    implementation for [Optimizer Amalgamation (ICLR '22)](https://openreview.net/pdf?id=VqzXzA9hjaX) using the `l2o` framework

</div>

---

## Past Projects

<div class="grid cards" markdown>

- :material-video-wireless-outline: [`red-rover`](https://radarml.github.io/red-rover/)

    [![GitHub](https://img.shields.io/github/v/release/RadarML/red-rover)](https://github.com/RadarML/red-rover)
    [![GitHub](https://img.shields.io/github/license/RadarML/red-rover)](https://github.com/RadarML/red-rover)

    our "third generation[^4]" radar spectrum data collection system

- :material-video-wireless-outline: [`rover`](https://github.com/wiseLabCMU/rover)

    ---

    our "second generation[^4]" radar spectrum data collection system

- :material-clouds: [`cirrus`](https://github.com/SilverLineFramework/runtime-manager)

    ---

    minimum viable [silverline-compatible](https://ieeexplore.ieee.org/document/11018768) stack for distributed benchmarking

- :material-bookshelf: [`l2o`](https://github.com/thetianshuhuang/l2o)

    ---

    optimization meta-learning framework for Tensorflow 2

- :material-chart-scatter-plot: [`bmcc`](https://github.com/thetianshuhuang/bmcc)

    ---

    C-accelerated Markov-Chain Monte Carlo implementation for Bayesian Clustering

</div>

[^4]: "First generation": a non-automated solution using only officially supported TI software; "Second generation": a partially automated and somewhat modular system relying on official TI software, with some custom implementations; "Third generation": a fully automated, modular, and tightly-integrated linux-based data collection system without any TI software dependencies on the data collection computer
