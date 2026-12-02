<!--
author:   Jolan Heyse
email:    trainingandconferences@vib.be
version:  0.0.1
language: en
narrator: UK English Female

icon:     https://vib.be/sites/vib.sites.vib.be/files/logo_VIB_noTagline.svg

comment:  This document shall provide an entire compendium and course on the
          development of Open-courSes with [LiaScript](https://LiaScript.github.io).
          As the language and the systems grows, also this document will be updated.
          Feel free to fork or copy it, translations are very welcome...

script:   https://cdn.jsdelivr.net/chartist.js/latest/chartist.min.js
          https://felixhao28.github.io/JSCPP/dist/JSCPP.es5.min.js

link:     https://cdn.jsdelivr.net/chartist.js/latest/chartist.min.css
link:     https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css
link:     https://raw.githubusercontent.com/vib-tcp/material-liascript/master/img/org.css
link:     https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.11.2/css/all.min.css
link:     https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@300&display=swap
link:     https://fonts.googleapis.com/css2?family=Open+Sans&display=swap

link:  https://raw.githubusercontent.com/vib-tcp/material-liascript/master/vib-styles.css

@edition:  1st 
@CourseTitle: Agentic Coding with GitHub Copilot

import:   https://raw.githubusercontent.com/vib-tcp/training_material_template/refs/heads/main/macro.md

-->

# Agentic coding with GitHub Copilot

Lesson overview
----------------

> <i class="fa fa-lock"></i> **License:** [Creative Commons Attribution 4.0 International  License](https://creativecommons.org/licenses/by/4.0/deed.en)
>
> <i class="fa fa-user"></i> **Target Audience:** Researchers, staff scientists, group leaders, industry professionals, trainers, training providers
>
> <svg xmlns="http://www.w3.org/2000/svg" height="14" width="16" viewBox="0 0 576 512"><!--!Font Awesome Free 6.5.1 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free Copyright 2023 Fonticons, Inc.--><path d="M384 64c0-17.7 14.3-32 32-32H544c17.7 0 32 14.3 32 32s-14.3 32-32 32H448v96c0 17.7-14.3 32-32 32H320v96c0 17.7-14.3 32-32 32H192v96c0 17.7-14.3 32-32 32H32c-17.7 0-32-14.3-32-32s14.3-32 32-32h96V320c0-17.7 14.3-32 32-32h96V192c0-17.7 14.3-32 32-32h96V64z"/></svg> **Level:** Beginner  
>
> <i class="fa fa-arrow-left"></i> **Prerequisites**  
> To be able to follow this course, learners should have:
> 
> 1. Basic programming experience (Python or other). You can find [opporutnities for Python and R courses](https://www.vibtrainingandconferences.be/events?text=programming&f%5B0%5D=status%3Aupcoming) if you need.
> 2. Familiarity with chat-based LLM tools. You can find opportunities for [genAI courses](https://www.vibtrainingandconferences.be/events?text=generative&f%5B0%5D=status%3Aupcoming) we offer.
> 3. Familiarity with Git is advisable. You can follow the introductory [course on Git and GitHub](https://www.vibtrainingandconferences.be/events?text=versioning&f%5B0%5D=status%3Aupcoming) if necessary.
>
> <i class="fa fa-bookmark"></i> **Description**  
> Are you ready to go beyond simple chat-based coding and unlock the power of structured, agentic workflows? In this hands-on workshop, you'll learn how to move beyond chat-based coding and design structured, agentic coding workflows. Using GitHub Copilot, you will learn to write effective prompts, leverage LLMs for multi-file coding tasks, and design workflows that plan, act, and iterate safely. You’ll also explore how to evaluate agent outputs, implement guardrails, and address important risks and governance issues. By the end of the training, you'll be able to use LLMs for structured coding tasks, design robust agentic workflows, and enhance productivity in your own projects.
>
> You can find the presentation that goes along with this material in the [presentation folder](./docs/presentation/).
>
> 
> <i class="fa fa-arrow-right"></i> **Learning Outcomes:**
> By the end of the course, learners will be able to:
>
> 1. Explain key concepts and terminology related to agentic coding (agents, planning loops, tools, guardrails).
>
> 2. Describe the agent loop (goal → plan → act → observe → revise) and its implications for software development.
>
> 3. Summarize common failure modes and risks of coding agents.
>
> 4. Write effective prompts and task descriptions that guide agent behavior.
>
> 5. Critically review agent-generated code for correctness, maintainability, and security.
>
> 6. Design an end-to-end agentic workflow for a realistic coding scenario.
>
> 7. Produce a reusable prompt or workflow template that can be applied in your own projects
>
> <i class="fa fa-hourglass"></i> **Time estimation**: 7 hours (1 day)
>
> <i class="fa fa-asterisk"></i> **Requirements:**
>
> 1. GitHub account (and Pro license preferrably). 
>
> [GitHub Copilot license](https://github.com/features/copilot/plans) or [GitHub Educational license](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-teachers-and-os-maintainers) for Teachers.
>
> 2. The (technical) installation requirements are described in the chapter ["Get ready"](./docs/chapter/01_get_ready_for_the_course.md).
>
> <i class="fa fa-envelope-open-text"></i> **Supporting Materials**:
> 
> 1. [Exercises and solutions](./exercises/)
> 2. [Slides](https://liascript.github.io/course/?https://raw.githubusercontent.com/vib-tcp/training_material_template/refs/heads/main/supplementary/chapter_01_presentation.md)  
> 
> ## Proposed Schedule
>
>> * 09:30 - 10:30 - Chat-based coding: capabilities and limits
>> * 10:30 - 10:45 - Coffee break
>> * 10:45 - 12:30 - Essential features of GitHub Copilot
>> * 12:30 - 13:30 - Lunch break
>> * 13:30 - 14:45 - Agentic control and workflow automation
>> * 14:45 - 15:30 - Responsible use of GitHub Copilot
>> * 15:30 - 15:45 - Coffee break
>> * 15:45 - 17:00 - Mini-project: implement an end-to-end agentic workflow
>
> <i class="fa fa-life-ring"></i> **Acknowledgement**:
>
> * [VIB Technologies](https://www.vib.be/)
>
> <i class="fa fa-money-bill"></i> **Funding:** This project has received funding from VIB.
>
> <i class="fa fa-anchor"></i> **PURL**: [<img src="https://raw.githubusercontent.com/vib-training-conferences/agentic-coding-with-github-copilot/refs/heads/main/docs/images/AgenticCodingZenodo.20344675.svg" width="200"/>](https://zenodo.org/records/20344675)
>
> # Authors and Contributors
>
> Authors
>
> [<img src="https://raw.githubusercontent.com/vib-training-conferences/training_material_template/refs/heads/main/docs/images/ORCID-iD_icon_vector.svg" width="20"/>](http://orcid.org/0000-0003-2179-0366) Jolan Heyse
>
> Contributors
>
> [<img src="https://raw.githubusercontent.com/vib-training-conferences/training_material_template/refs/heads/main/docs/images/ORCID-iD_icon_vector.svg" width="20"/>](https://orcid.org/0000-0001-5958-0669) Bruna Piereck
> 
> ## Citing this lesson
>
> Please cite as:
>
> Heyse, J. (2026, May 22). Agentic Coding with GitHub Copilot. Zenodo. https://doi.org/10.5281/zenodo.20344675
>
> # Chapters List
>
> | Chapter | Title | 
> | :---    |:---   |
> |1        | [Get Ready for the course](./docs/chapter/01_get_ready_for_the_course.md)|

# References

Here are some great tips for further learning:

- GitHub Copilot official documentation ([link](https://docs.github.com/copilot))
- GitHub Copilot Chat cheat sheet ([link](https://docs.github.com/en/copilot/reference/chat-cheat-sheet))
- GitHub Copilot Customization cheat sheet ([link](https://docs.github.com/en/copilot/reference/customization-cheat-sheet))
- Cline official documentation ([link](https://docs.cline.bot/cline-overview))

# Workshop and Material organization

> We are using the interactive Open Educational Resource online/offline course infrastructure called LiaScript.
> It is a distributed way of creating and sharing educational content hosted on github.
> To see this document as an interactive LiaScript rendered version, click on the
> following link/badge: [LiaScript](https://liascript.github.io/course/?https://raw.githubusercontent.com/vib-tcp/training_material_template/main/README.md)

# About us

*About ELIXIR Training Platform*

The ELIXIR Training Platform was established to develop a training community that spans all ELIXIR member states (see the list of Training Coordinators). It aims to strengthen national training programmes, grow bioinformatics training capacity and competence across Europe, and empower researchers to use ELIXIR's services and tools.

One service offered by the Training Platform is TeSS, the training registry for the ELIXIR community. Together with ELIXIR France and ELIXIR Slovenia, VIB as lead node for ELIXIR Belgium is engaged in consolidating quality and impact of the TeSS training resources (2022-23) (https://elixir-europe.org/internal-projects/commissioned-services/2022-trp3).

The Training eSupport System was developed to help trainees, trainers and their institutions to have a one-stop shop where they can share and find information about training and events, including training material. This way we can create a catalogue that can be shared within the community. How it works is what we are going to find out in this course.

*About VIB and VIB Technologies*

VIB is an entrepreneurial non-profit research institute, with a clear focus on groundbreaking strategic basic research in life sciences and operates in close partnership with the five universities in Flanders – Ghent University, KU Leuven, University of Antwerp, Vrije Universiteit Brussel and Hasselt University.

As part of the VIB Technologies, the 12 VIB Core Facilities, provide support in a wide array of research fields and housing specialized scientific equipment for each discipline. Science and technology go hand in hand. New technologies advance science and often accelerate breakthroughs in scientific research. VIB has a visionary approach to science and technology, founded on its ability to identify and foster new innovations in life sciences.

The goal of VIB Technology Training is to up-skill life scientists to excel in the domains of VIB Technologies, Bioinformatics & AI, Software Development, and Research Data Management.

--------------------------------------------

*Editorial team for this course*

Authors: @[orcid(Jolan Heyse)](https://orcid.org/0000-0003-2179-0366)

Technical Editors: Bruna Piereck

License: [![CC BY SA](img/picture003.jpg)](https://creativecommons.org/licenses/by-sa/4.0/deed.en)

```json   @JSONLD
{
  "@context": "https://schema.org/",
  "@type": "LearningResource",
  "@id": "https://vib-training-conferences.github.io/agentic-coding-with-github-copilot/",
  "http://purl.org/dc/terms/conformsTo": {
    "@type": "CreativeWork",
    "@id": "https://bioschemas.org/profiles/TrainingMaterial/1.0-RELEASE"
  },
  "description": "In this course we will go beyond chat-based interactions and explore the capabilities of coding agents with GitHub Copilot.",
  "keywords": "AI, LLM, GitHub Copilot, agentic coding, software development, workflow automation",
  "name": "Agentic Coding with GitHub Copilot",
  "license": "https://creativecommons.org/licenses/by/4.0/",
  "educationalLevel": "beginner",
  "competencyRequired": "none",
  "teaches": [
    "Explain key concepts and terminology related to agentic coding (agents, planning loops, tools, guardrails).",
    "Describe the agent loop (goal → plan → act → observe → revise) and its implications for software development.",
    "Summarize common failure modes and risks of coding agents.",
    "Write effective prompts and task descriptions that guide agent behavior.",
    "Critically review agent-generated code for correctness, maintainability, and security.",
    "Design an end-to-end agentic workflow for a realistic coding scenario.",
    "Produce a reusable prompt or workflow template that can be applied in your own projects"
  ],
  "audience": "researches, staff scientists, group leaders, industry professionals, trainers, training providers",
  "inLanguage": "en-US",
  "learningResourceType": [
    "tutorial"
  ],
  "author": [
    {
      "@type": "Person",
      "name": "Jolan Heyse"
    }
  ],
  "contributor": [
    {
      "@type": "Person",
      "name": "Jolan Heyse"
    }
  ]
}
```











