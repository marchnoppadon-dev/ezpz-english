# Part 5: Incomplete Sentences

Write {{count}} Part 5 items for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains: {{domains}}.

## Format
One sentence with one blank (written "______"). Four options.

## question_type mix (per 30 items)
| question_type | count | tests |
|---|---|---|
| word_form | 9 | noun/verb/adjective/adverb chosen by the slot |
| tense_voice_agreement | 5 | tense, active/passive, subject-verb agreement, conditionals |
| preposition | 4 | by/until, during/while, despite, between/among |
| conjunction_connector | 4 | although/however/unless/in case/so that |
| pronoun_determiner | 3 | her/hers/herself, whose/which, each/every |
| vocabulary_collocation | 5 | all four options the same part of speech |

## Spec
- Sentences are 12-25 words, always in a work or business context.
- word_form: all four options share one root (decide/decision/decisive/decisively).
- Easy items are solvable from the words next to the blank. Hard items need the whole sentence, an idiom or a collocation (meet a deadline, place an order).
- vocabulary_collocation: all four options must be grammatical in the slot. Only one fits the meaning or collocation.
- Order items so difficulty rises through the set. Mix types (no more than 2 of the same type in a row).

## Extra fields per item
"stem": "Sentence with ______ for the blank."
"options": {"A": "...", "B": "...", "C": "...", "D": "..."}
