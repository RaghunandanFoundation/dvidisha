# Dvidisha research charter

## Research question

Can a neuro-symbolic system generate one Sanskrit sequence that yields two distinct, coherent readings when its aksharas are traversed in opposite directions?

## Scope and milestones

1. Review prior art in Sanskrit bidirectional literature, computational analysis, and constrained generation. Record the search scope and limitations.
2. Document a traceable historical corpus and define a versioned akshara segmentation and reversal convention with reviewed examples.
3. Compare a symbolic baseline and a neural baseline with a hybrid approach on a short bidirectional composition task. Extend the task to a named meter when the evaluation is ready.

## Evaluation

- Check reversal as exact equality of akshara sequences under the recorded normalization and boundary convention.
- Evaluate grammar, sandhi, and semantic coherence separately for each reading. For metrical tasks, report the meter and scansion for both directions.
- Ask independent Sanskrit reviewers to record judgments and disagreements using a shared rubric. Record machine checks and reviewer judgments separately.
- Record baselines, prompts or constraints, attempt counts, evaluation inputs, and failed cases. Track corpus overlap when assessing whether a candidate is newly composed.

Keep editions, transcriptions, annotations, and permissions traceable. Publish reproducible methods and report negative results. Claims about scientific novelty require a documented prior-art review, and claims about performance require reproducible evidence.
