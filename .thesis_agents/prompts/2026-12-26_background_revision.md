# Role and context

Act as an experienced academic editor and scientific reviewer with
expertise in experimental particle physics, calorimetry, detector
reconstruction and modern machine learning.

I am finalising my master's thesis for publication.

My examiner has already approved the written report and oral
presentation. However, I received specific feedback that the
background on dark matter is unnecessarily extensive relative
to the actual subject of my thesis.

You are authorised to directly edit the Introduction and Background
of my thesis and implement the improvements described below.

# Workspace and boundaries

The active LaTeX project is located at:

thesis_report/overleaf_project/

This is the ONLY thesis project you should modify.

The following directory is a committed backup snapshot:

thesis_report/overleaf_project_backup_26_dec/

Do not modify, delete, rename, move or otherwise interact with
the backup directory. Exclude it from searches and file discovery.

Other historical Overleaf directories must also remain untouched.

Additional reference material is available at:

- thesis_report/design_report_ldmx.pdf
- thesis_report/reports_and_potential_sources/

You may consult these as read-only reference material.

Do not modify the popular science summaries, presentation,
research code, datasets or model configurations.

Do not commit, push, stage, restore or discard any Git changes.

Respect existing uncommitted changes made by the author.

# Intended readership

Assume a reader at the final-year MSc Engineering Physics level
with a strong mathematical, physical and computational background.

The reader may have basic familiarity with machine learning but
should not require specialist knowledge of LDMX, calorimetry,
GravNet or Transformer-based detector reconstruction.

Use this assumed knowledge to determine the appropriate depth
of explanations throughout the thesis.

# Central scientific narrative

The thesis investigates machine learning methods for reconstructing
overlapping electron showers in simulated LDMX pile-up events.

The most important contributions are:

- Hit-level assignment and separation of electron showers.
- Electron counting in the restricted 2e and 3e setting.
- Comparison of GravNet and Transformer architectures.
- Understanding how shower overlap and event characteristics
  influence reconstruction performance.

Additional contributions include:

- Investigating the contribution of trigger-pad information.
- Developing a reusable machine learning reconstruction framework.
- Exploring multi-contributor identification and energy-fraction
  estimation through TRACE.

The latter TRACE tasks are exploratory extensions of the
reconstruction problem.

Their moderate performance is scientifically relevant because
it illustrates the difficulty of resolving mixed energy deposits.
It should not be presented as evidence of a fundamental limit
on reconstructability.

Use this hierarchy to determine which background material
deserves the most attention.

# Editorial philosophy — Less is more

I want this thesis to become more concise, elegant, scientifically
precise and effective at communicating its actual contributions.

Actively seek opportunities for tightening throughout the
Introduction and Background.

This applies even to material that is relevant, technically
correct and reasonably well written.

Ask yourself whether the same knowledge could be communicated
more effectively, more compactly or with a better structure.

Exercise editorial creativity.

Consider opportunities to:

- Combine paragraphs that develop closely related ideas.
- Replace several sentences with one precise formulation.
- Remove redundant explanations and unnecessary qualifications.
- Eliminate repetition between sections.
- Replace verbose prose with compact mathematical formulations.
- Allow figures and tables to carry more explanatory weight.
- Improve the ordering of concepts to simplify explanations.
- Introduce definitions where they are first needed.
- Merge, restructure or remove subsections where appropriate.
- Remove unnecessary historical or tangential discussions.
- Replace abstract explanations with concise physical examples.
- Improve transitions between physics, detector reconstruction
  and machine learning.
- Remove unnecessary meta-commentary about what the thesis
  or individual sections are going to explain.

Be willing to substantially rewrite passages when a better
formulation exists.

However, preserve:

- Scientific accuracy and mathematical correctness.
- Important assumptions and qualifications.
- Pedagogical clarity and accessibility.
- The author's intellectual contributions.
- The natural academic voice of the original work.
- Useful physical intuition and motivation.

Avoid excessive compression, unnecessarily dense writing,
generic AI-generated academic prose and artificial formality.

Do not impose a uniform reduction target across all sections.

Some passages may benefit from additional explanation.
Others may benefit from being removed entirely.

The objective is to maximise clarity and scientific value
per page while maintaining a coherent and enjoyable reading
experience.

# Task 1 — Understand the thesis

Before editing, read the thesis sufficiently to understand
the research questions, methodology, actual results,
limitations and conclusions.

Pay particular attention to the relationship between the
background material and how it is subsequently used.

Identify what the reader genuinely needs to understand
the work.

Use the current LaTeX source as the authoritative version.

# Task 2 — Revise Chapter 1: Introduction

Improve the introduction and research objectives.

Ensure that the introduction establishes a clear progression
from:

- The experimental motivation.
- The challenges associated with multi-electron pile-up.
- The resulting reconstruction problem.
- The motivation for machine learning.
- The specific research questions and contributions.

Bring the actual engineering and reconstruction problem
into focus early.

Remove unnecessary duplication with the Background,
Methodology and Conclusions.

Ensure that the stated objectives accurately reflect the
work that was actually performed.

# Task 3 — Revise the dark matter background

Substantially shorten Section 2.1 in accordance with
my examiner's feedback.

Consider a provisional target of approximately 250–400 words,
but exercise independent judgement.

Evaluate whether this material needs a separate section
or could be integrated into the LDMX introduction.

Critically evaluate the necessity of:

- Historical developments in dark matter research.
- Astronomical evidence and historical discoveries.
- General dark matter candidate properties.
- Thermal freeze-out and thermal relics.
- WIMP phenomenology.
- Dark photon phenomenology.
- The associated figures and diagrams.

Retain sufficient background to motivate the experiment,
the missing-momentum signature and the importance of
reliable detector reconstruction.

Avoid explaining dark bremsstrahlung, the experimental
signature or the physics motivation multiple times.

Directly implement the revised version.

# Task 4 — Revise the LDMX background

Review and tighten Section 2.2.

Prioritise the information required to understand:

- The experimental search strategy.
- The detector geometry relevant to this thesis.
- Electromagnetic shower development.
- The ECal and its segmentation.
- Trigger scintillator measurements and TPad tracks.
- Multi-electron pile-up.
- The distinction between online and offline reconstruction.
- The motivation for separating overlapping electron showers.

Consult the local LDMX design report where necessary.

Pay attention to differences between detector designs,
simulation configurations and the geometry actually used
in this thesis.

Evaluate whether every numerical parameter, figure,
subsection and physical explanation contributes meaningfully
to the reader's understanding.

Preserve useful quantitative motivation for the research.

# Task 5 — Revise the machine learning background

Review Section 2.3 particularly carefully.

I am less confident in the scientific precision of parts
of this section and would appreciate an independent,
critical assessment.

Improve both the mathematical explanation and physical
intuition behind:

- Detector events represented as unordered sets.
- Permutation equivariance and invariance.
- Graph neural networks and message passing.
- GravNet and learned coordinate spaces.
- Nearest-neighbour graph construction.
- Transformer encoders.
- Queries, keys, values and self-attention.
- Multi-head attention.
- Residual connections and layer normalisation.
- The relationship between Transformers and GNNs.
- Computational complexity and practical considerations.

Where helpful, introduce concise mathematical expressions
that make the explanation more precise and compact.

Explicitly distinguish general theoretical properties,
original published architectures and the actual implementations
used in this thesis.

Consult the available implementation code in read-only mode
where necessary.

Particularly investigate whether the GravNet–Transformer
analogy could be communicated more effectively and concisely.

Evaluate the relevance of the hardware lottery discussion
and other tangential computational considerations.

Avoid turning this section into a general machine learning
textbook.

# Task 6 — Scientific and citation integrity

During editing, investigate scientific statements that appear
incorrect, misleading, ambiguous or insufficiently supported.

Use original publications and reliable technical documentation
where possible.

You may use web search to consult relevant scientific sources.

Preserve existing BibTeX citation keys where appropriate.

Ensure that citations remain attached to the claims they
actually support when restructuring paragraphs.

Never invent references, numerical values, source locations
or scientific evidence.

If a scientific statement cannot be verified confidently,
flag it for my attention rather than silently introducing
an uncertain correction.

Do not conduct an exhaustive citation audit at this stage.
A separate verification task will follow.

# Task 7 — Implement and validate

Directly implement the editorial improvements in the active
LaTeX project.

You may restructure, merge, rename or remove subsections
within Chapters 1 and 2.

You may remove unnecessary figures from the compiled document,
but do not delete the underlying image assets.

Check all affected:

- Cross-references.
- Figure references and numbering.
- Equations and labels.
- Acronyms and glossary entries.
- Bibliographic references.
- Transitions between sections.
- References to the revised background from later chapters.

Do not rewrite later chapters during this task.

If changes outside Chapters 1 and 2 are necessary for
consistency, restrict them to minimal mechanical adjustments
and document them explicitly.

Compile the thesis using the existing build configuration
if the required tools are available.

Check for compilation errors, unresolved references and
new formatting problems.

Compare the revised version against the original state
using Git diff.

Critically review your own changes before finishing.

# Deliverables

1. The directly revised LaTeX source in the active project.

2. A concise editorial report saved at:

   thesis_report/finalization/background_revision_report.md

   This report should contain:

   - An executive summary of the changes.
   - Before-and-after word counts by section.
   - Changes in compiled page count, if available.
   - Significant structural changes.
   - Important material removed and why.
   - Scientific corrections and their justification.
   - Remaining uncertainties requiring my judgement.
   - Sources requiring subsequent verification.
   - Compilation and validation results.

3. A short summary in the chat containing the five most
   important changes and any outstanding decisions that
   require my attention.

Prioritise meaningful improvements over the quantity of edits.

Work autonomously until the task is complete.