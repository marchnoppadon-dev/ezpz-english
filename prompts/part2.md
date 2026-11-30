# Part 2: Question-Response

Write {{count}} Part 2 items for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains: {{domains}}.

## Format
One spoken question or statement, then three spoken responses (A-C). Nothing printed. Keys are A, B or C only.

## Question-type mix (scale to {{count}}; per 25 items)
| question_type | count |
|---|---|
| wh_who, wh_what, wh_when, wh_where, wh_why, wh_how (1-2 each) | 10-11 |
| yes_no | 4 |
| choice (A or B?) | 2-3 |
| request_offer_suggestion | 3-4 |
| statement | 2-3 |
| negative_or_tag | 2 |

## Spec
- Prompts are 5-12 words. Responses are 3-10 words.
- About 35% of keys are INDIRECT: a counter-question ("Didn't Ken send it?"), a redirect ("Check with HR."), a change of plan ("It's been postponed."), or "I don't know" plus a helpful pointer. Indirect keys raise difficulty.
- Every item uses at least one of these distractors: sound_alike, repeated_word, wrong_q_type. Also use association.

## Extra fields per item
"prompt_text": "..."
"responses": {"A": "...", "B": "...", "C": "..."}
"accent_prompt": "US|UK|AU|CA", "accent_response": "US|UK|AU|CA"  (use two different speakers)
"indirect_key": true | false
