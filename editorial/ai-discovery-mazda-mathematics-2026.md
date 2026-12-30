# From Mazda to Mathematics: How AI Changed the Process of Discovery in 2026

*HomeForge | 2026 in Review: Science and Engineering | December 30, 2026*

In December, Mazda engineers and OpenAI researchers reported that AI agents had spent hours designing, testing and refining vehicle components in simulation. In September, an internal OpenAI model produced a proposed proof for a mathematical problem that had frustrated researchers for decades. Google DeepMind made predictions about billions of possible DNA variants available to researchers, and Anthropic ended the year offering up to $100 million for scientists to investigate model-generated biological research leads.

These aren't four unrelated demonstrations. They point toward a meaningful change in the role of AI: it is increasingly involved in the process by which new knowledge and designs are generated. But the same stories also demonstrate the difference between generating promising results and knowing whether those results are right.

## Mazda's example: Better designs are not always better cars

One of the most practical case studies of the year came from the December 9 report on OpenAI's collaboration with Mazda. The teams explored how AI agents using professional engineering software could contribute to crash-safety and aerodynamic design. They tested alternatives, examined simulation results and refined their work.

In one simulation of a crash-energy absorber responding to specified engineering constraints, an AI-generated design absorbed nearly twice the energy of a simple rectangular starting blank while remaining lighter and preserving the same peak transmitted force. It is important to note the comparison is with that initial blank, not a claim that a production Mazda's crash performance doubled. [OpenAI–Mazda research report](https://openai.com/index/mazda-openai-automotive-design-astra/).

On the aerodynamics side, Astra reportedly found a modification that improved a local airflow metric by 12.8%. When engineers evaluated it in a more comprehensive simulation, however, the vehicle's overall drag increased. The apparent improvement at the front interacted negatively with airflow toward the rear. That is exactly the sort of outcome that makes system-level testing indispensable.

The team subsequently coordinated four groups of four AI agents to explore whole-vehicle aerodynamics using a 2017 CX-5. Simulations indicated that combining promising ideas from separate regions could reduce estimated drag by 9.3% relative to the baseline. The researchers also explored statistical approximations of complex simulations to accelerate the design search. [OpenAI–Mazda collaboration](https://openai.com/index/mazda-openai-automotive-design-astra/).

The point isn't that real vehicles have suddenly become nine percent more efficient or that crash certification can be left to an AI model. These are simulation results. They need physical validation and consideration of constraints outside the particular metric. The more important point is that several automated design loops can explore alternatives concurrently, giving engineers more room to ask questions that would previously have been too time-consuming to investigate. A human still needs to determine what a better car is.

The research also illustrates a problem for ordinary 3D-printing enthusiasts. A visually convincing part is not necessarily a mechanically viable one. An agent can produce and refine a CAD model much faster than most hobbyists could do from scratch, but it does not automatically understand the fit tolerances of every vehicle, the actual temperature of a parked automobile, or what materials will survive years of vibration. Those are empirical questions that call for measurement, prototype testing and, where relevant, appropriate professional validation.

## The mathematical frontier advanced at an astonishing pace

Even more remarkable were claims that model-assisted research had tackled some of the world's best-known open problems in mathematics. On September 8, OpenAI reported that an experimental internal system had produced a proof showing finite-time singularity formation in a version of the Navier–Stokes equations. These equations describe the dynamics of fluids such as water and air. The apparent solution addressed a problem that the Clay Mathematics Institute designated one of its seven Millennium Prize Problems.

OpenAI said another solution, tackling a related version, had been developed by mathematicians Levent Alpöge and Tristan Buckmaster; the organization recognized their priority and said it did not intend to claim the prize. This was an extraordinary result with distinct questions around attribution and verification. [OpenAI's September 8 report](https://openai.com/index/navier-stokes-solution/) | [Clay Mathematics Institute's September announcement](https://www.claymath.org/news/navier-stokes-announcement/).

The pace did not slow. On November 20, Alpöge announced a formally verified proof of the Riemann Hypothesis, a problem dating to 1859 with deep connections to prime numbers. On December 19, an OpenAI mathematical repository added manuscripts addressing the Birch and Swinnerton-Dyer conjecture, with further results added December 25. These announcements were of historic significance, but neither formal verification nor a press release by itself establishes that a Clay prize has been awarded. [Clay's December 23 update](https://www.claymath.org/news/millennium-prize-problems-update-2/) | [OpenAI's mathematical repository change history](https://github.com/openai/math/blob/main/history.md).

Clay's process for evaluating a proposed solution requires publication in a qualifying outlet, at least two years since that publication, and general acceptance in the mathematical community. Its December statement specifically acknowledged the intellectual work that remained in attaining human understanding of the proposed breakthroughs. [Millennium Prize rules](https://www.claymath.org/millennium-problems/rules/).

That distinction is more than academic bureaucracy. A proof assistant such as Lean can verify that a conclusion follows from a formally specified statement and assumptions. Mathematics also values the insight of a proof: why it works, how it relates to other results, whether its formal statement is the intended problem, and what further research it enables. The AI industry can make huge progress on generating rigorous artifacts while leaving questions of meaning, novelty and attribution to the broader research community.

OpenAI's September 21 announcement of an independent mathematics advisory group makes this bottleneck concrete. The group was established to advise on the significance, dissemination and standards of emerging results. Google, for its part, described Cogentic, a multi-agent system using Gemini for generating, checking and refining mathematical proofs. When research artifacts can be generated more quickly than experts can read them, the process of reviewing and explaining research becomes an increasingly important part of the scientific workflow. [OpenAI math advisory group](https://openai.com/index/advisory-group-on-mathematics-and-ai/) | [Google proof-discovery research](https://research.google/blog/mathematical-proof-discovery-with-gemini/).

## Biology has its own version of the verification problem

Google DeepMind's AlphaGenome Atlas offered a compelling example of a specialized AI system. Released in the fall, it provided molecular predictions for approximately nine billion possible single-letter changes in the human genome. The usefulness of such a resource comes from narrowing the enormous space of possible genetic changes into candidates researchers can prioritize. Individual predictions are neither clinical diagnoses nor proof of a disease mechanism. [AlphaGenome Atlas](https://deepmind.google/blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome/).

Anthropic's December Claude Conjectures initiative used a different approach. It published a catalog of several hundred research candidates refined with human scientists and offered up to $100 million in funding for researchers to investigate promising ideas. The grant program is evidence of interest and investment, not evidence that hundreds of discoveries have been confirmed. [Claude Conjectures](https://www.anthropic.com/conjectures).

This matters because biology does not provide a simple digital test for most questions. An algorithm can score an engineering design using simulated airflow. A proof checker can inspect a formal mathematical argument. A candidate biological hypothesis often needs a controlled physical experiment, replication, and interpretation of results. A model can help identify better candidates and a scientist can pursue them, but nobody should confuse promising computational output with an approved medicine or demonstrated patient benefit.

## The most consequential case might be AI helping to develop AI

The scientific use most likely to influence the speed of future AI progress is the use of existing AI systems to conduct research on the next generation.

In its December 23 update to a November report, OpenAI said logged experiments per active experimenter in late November were 2.83 times its 2025 baseline. It also extended an internal capability measure to seven previously unpublished models and estimated that its aggregate scores had increased more in 2026 than 2025. The company explicitly cautioned that its token-use measures covered only part of its research activity and that API-equivalent values were not the actual costs incurred. [OpenAI research-acceleration report](https://openai.com/index/research-acceleration-jagged-frontier/).

Why does this matter? Improving a model's ability to write software, coordinate experiments and identify better approaches could allow that model to contribute to the development process of a future model. If the future model is better at those same tasks, the cycle could repeat. This is a possible feedback mechanism, not necessarily an autonomous intelligence explosion.

Independent research reinforces both the possibility and the caveat. METR's November assessment described rapid gains in software-related tasks relevant to AI research and explained why existing task evaluations had become less informative near the frontier. Its findings did not establish that a single AI system could build the next generation without human intervention. [METR Q4 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/).

The missing pieces may include conceptual judgment, research taste, infrastructure constraints, human oversight, evaluation design and deciding which results merit follow-up. Researchers do not benefit from generating a million experiments if they lack the tools and time to interpret those experiments. An unusually capable agent does not by itself eliminate these constraints.

## The common lesson behind all four examples

Across automotive engineering, mathematics, biology and model development, the pattern keeps repeating: AI expands the space of things we can try. It builds candidate designs, drafts possible proofs, suggests hypotheses and automates computationally intensive procedures.

When generating an idea is expensive, people naturally become selective about what they attempt. When generation becomes cheap, we may explore more widely, but we face a different problem: determining which results merit belief and action. A high-performing model can accelerate effort up to a point, while a poorly chosen objective can make it extremely efficient at doing the wrong thing.

That is why I think the next phase of applied AI is about verification just as much as intelligence. In science, verification preserves research integrity. In engineering, it establishes whether a solution fulfills the actual requirement rather than a simplified proxy. In personal technology, verification might be nothing more glamorous than checking that an automation moved the correct file, sent nothing without permission, and finished with the expected result.

Frontier models have begun changing how novel work is produced. The most valuable human contribution may increasingly be the ability to decide which problems matter, define what success really looks like, and recognize when an apparent breakthrough still needs to be tested.

---
*Editorial scope: Research and official reports available through December 30, 2026; announced mathematical results remain subject to community scrutiny, and simulation or predictive results do not establish real-world safety, clinical outcomes or manufacturing claims.*
