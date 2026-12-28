# Editorial review of the English popular science summary

**I recommend [v3](popular_science_summary_en_v3.md).** The reader gets to try the task. Stepping back from the painted wall makes it intuitive that a Transformer could use distant readings to interpret one cell. [V2](popular_science_summary_en_v2.md) makes the stronger pitch to dark matter enthusiasts and retains GravNet, but the author’s own puzzle arrives later.

The draft’s strengths are its personal voice and two well-chosen images. The results ask readers to keep switching between readings, energy and whole events. Give them one cell to keep in mind throughout.

| Draft idea | Editorial judgement |
|---|---|
| Call pile-up a “core issue” | Too broad. Explain what rejecting crowded events would cost in wasted beam. |
| Longer or shorter introduction | The shorter one reads better. Both imply inevitable merging. Multiple beam electrons in one readout window constitute pile-up. Their showers **can** overlap. Introduce “pile-up” and “reconstruction” after the problem. |
| “Apparently” missing momentum | Cut the adverb. Momentum is conserved. V2 explains how overlooking an ordinary particle could mimic the imbalance. |
| Billiards first | Yes, before the physics in both. The analogy illustrates inference from motion. The experiment would produce invisible particles in the collision. |
| “Energetic” and the paint | Keep “energetic” to motivate the cascade. One colour removes an easy visual label. Ask which splash supplied more since both may have contributed. |
| “Smart”, flexible and distinct from rules | Shuffle a variable-length list. Positions still matter. The interesting learned behaviour is how other readings inform one prediction. Rules can handle unordered data too. No general superiority was tested. |
| More questions and a wider view | Let readers form an answer. Return to the paint for the harder question about shares. Let the invisible ball carry the theme at the close. |
| Reusable software | Give it a paragraph. V2 shows how to compare models fairly. V3 proposes a specific experiment from the thesis outlook. Both convey more than a list of fine-tuning features. |

## Three possible openings

**A · How do you spot a particle that slips away unseen?**

> The cue ball changes course halfway across an empty billiard table. If you could measure its motion precisely enough, what could you tell me about the ball you couldn’t see?

Strong motive, weaker indication of the thesis topic. V2 pairs this route with a headline naming electron showers.

**B · Which electron left that mark?**

> Two electrons set off showers of particles. A tiny cell in the detector catches some energy from each and reports a single number. Where would you look for a second clue?

The clearest engineering opening. V3 starts one step earlier, with paint, so the reader can suggest a solution without knowing how a detector works.

**C · Two electrons or three?**

> In 100,000 simulated events, my neural network got that choice wrong just 17 times. Working out which readings belonged together was a different matter.

Sharpest surprise, greatest risk of readers remembering an almost perfect score for shower separation. Keep this result until the task is clear.

V3 moves from B through learning and assignment to C. Energy sharing and the next experiment follow. Closing with A lets readers discover why the puzzle matters.

## Scientific checks against the live thesis

- [Background](../overleaf_project/sections/2theory.tex) and [Introduction](../overleaf_project/sections/1introduction.tex) support the beam trade-off, momentum argument, layered showers and upstream clues. The [results chapter](../overleaf_project/sections/5Results.tex) reports averages of 247 and 355 readings per event.
- [Methodology](../overleaf_project/sections/4Methodology.tex) and the [baseline table](../overleaf_project/config/tables/results_baseline_performance.tex) confirm separate fixed-count models, simulated noise removed and one global matching of shower labels per event. For two and three electrons, the Transformer assigned 84.20% and 74.84% of readings correctly by largest energy contribution. Greater overlap was associated with more errors, with considerable variation at a given separation.
- The draft’s “of all energy correctly reconstructed” changes the meaning of the weighted score. I cut the extra pair of numbers. If restored, use “Weighting the points by energy raised these figures to around 90 and 83 per cent, respectively.”
- The [TRACE table](../overleaf_project/config/tables/results_contributor_performance.tex) gives 99.983% for two versus three, hence 17 errors in 100,000 test events. Its 72.41% exact contributor score covers **all** evaluated readings, including pure and mixed deposits. I omitted it. The difficulty with energy shares is a model result, with no established physical limit.
- [Conclusions and Outlook](../overleaf_project/sections/7Conclusion.tex) supports the software examples. The proposed retraining comparison differs from removing measurements only at test time. The study used stored simulations without a dark matter signal. Real data, real-time selection and improved search sensitivity remain unproven.

## LTH validation

| Visible text, including spaces | V2 | V3 |
|---|---:|---:|
| Headline | 57 | 54 |
| Introduction | 174 | 168 |
| Introduction words | 30 | 33 |
| Main body | 2,885 | 2,882 |
| Main body with Windows line endings | 2,905 | 2,910 |

Python counted Unicode characters, including both line breaks between body paragraphs. It excluded Markdown heading and italic markers, separators between sections and the final file newline. An A4 estimate with 25 mm margins, 11 pt Times New Roman on 13 pt lines and 4 pt paragraph gaps put each 16 pt bold headline on one line. Both full articles fit comfortably. LUP typography may differ.

| LTH assessment item | V2 | V3 |
|---|---|---|
| Headline or lead summarises the work | Pass. Aim, method and simulation are explicit. | Pass. The headline identifies the task and the lead lets readers try it. |
| Popular science throughout | Pass. Familiar collision first, terms after examples. The two model names add some weight. | Pass. The wall, detector layers and return to one cell carry the explanation. |
| At least the first four questions in section 5 | Pass. Assignment and count results, pile-up, beam use and repeatable tests of new models. | Pass. Same results, crowded readings, cost of rejection and a concrete sensor comparison. |
| Headline and body limits | Pass. Under 100 and 3,000 characters. | Pass. Under 100 and 3,000 characters. |

**Feed and reading aloud.** Both complete leads fit within 200 characters. V2’s echo of “trace” connects the mystery to the work immediately. V3’s short instructions leave a natural pause for the reader’s guess. Its headline does more work because the feed omits dark matter. Both separate the two percentages into different sentences and give the counting surprise its own paragraph. V3 has the more conversational rhythm and the stronger last line.

Both cover the optional surprise and method questions and contain no sensitive operational details. This is an editorial assessment. An independent lay reader has not tested either version.

## My, Eliot the author's, thoughts

* Among the openings I think B might be the strongest even though I like opening A the best. Opening A is the issue that LDMX is dealing with and this is the root cause of why LDMX is difficult in my opinion, though it is not very specific to my work if I have to be honest. Option B is closer to my work and also a strong opener so that is why I think it is the best probably. Option C puts too much emphasis on a result that is limited so it is definitely not a highlight even though the result is initially promising. At the same time idfk I feel like the opener in B is too inspecific one is also missing out on the bigger picture kind of. 

* I want to include the TRACE model in the popular science summary because I think it gives the reader a concrete example of a ML model and it plants the idea of a general model that supplies many reconstructions at once. 

* Overall thoughts version 2: 
  * The text is accessible and that is a strength, however, the text has too many paragraph and the text feels stoic as you start over on a new paragraph all the time and it is more difficult for the reader to get an overview. 
  * The popular science summary also acts a little bit like an abstract in the sense that it summarizes and highlights the more important parts. 
  * The idea with TRACE is that it does the untangeling AND guesses the number of electrons and what electrons were in the mix. The untangling trained models and experiments are made in a controlled environment where the number of electrons is already implicitly informed to the models and the purpose with TRACE is to take a step towards a general analysis model that take any event display as input and deduce the number of electrons, separate the showers and so on. The initialm models are useless in a practicall sense they are more a controlled experiment and a stepping stone to go to something more real. TRACE was not adjusted to be able to work in a production environment but that would be the next steps to test that and also to run it on lower resolution data that is accessible at that stage in real time. This is not something that all has to be explicitly said but that is the context that is WHY TRACE was made as a step towards that type of model where ML can be used for real use for LDMX. 
  * I think I would still choose version 1 over version 2 even though I like many of the improvements in version 2. I think that version 1 has a better read thread and gives the reader a better overview its flaws can be fixed where the anoligies are put first instead of alst and where some formulations can be simplified for more popular science summary proper wording

* Overall thoughts version 3: 
  * This one is very interesting it is read as a stream of thought almost and tells a little story of how stuff was made practically. It is very accessible and kind of cool and it also portrays the practical issue I had quite clearly.
  * It still also is hurt by having too many paragraphs in my opinion. It becomes stoic to read. Too stoic. 
  * "I built a network called TRACE" should rather be "I built a network I named TRACE" to make it clear that it is not something I found online. 
  * I think if version 3 could be rewritten into 5-6 paragraphs in total still in line with the LTH rules and limitations it could be more interesting. 
  * It is maybe a smudge too newbie-friendy it is almost catered to a child and not an adult. 
  * I think mentioning or explaining the context of LDMX should not be last it should be early. 
  * It is correct that the problem should be stated in an analogy early on for the reader and how it ties into LDMX
  * After this I should say what I did and propose the tool that I have used 
  * I should mention that I tested two variants with one similarity and maybe even mention the context that gravnet has been popular in HEP but the recent rise in popularity of the similar alternative transformer makes this also an architecture of interest this argues for why I tested these models it seems quite random now otherwise. 


* Overall assessment: It was an interesting read of both for sure it gave new ideas but I would still choose version 1 it feels more safe and home I would just want to work on that a little more I have yet to be convinced of what version 2 and 3 proposes they need more work. 