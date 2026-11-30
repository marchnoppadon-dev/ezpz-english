# Part 7: Reading Comprehension

Write {{count_sets}} Part 7 sets of kind {{passage_kind}} (single | double | triple) for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains: {{domains}}.

## Full-test layout (for reference)
- single: 10 sets, 2-4 questions each, 29 questions total. Passages go from short to long.
- double: 2 sets x 5 questions = 10
- triple: 3 sets x 5 questions = 15

## Passage types
email, letter, memo, notice, advertisement, text_message_chain (2 people, REQUIRED in the single section), online_chat (3+ people, REQUIRED in the single section), form, invoice, schedule, article, review, web_page

## Length
Single passages: 60-300 words. Multi-passage sets: 80-250 words each. Chats show timestamps, e.g. "Lena Ortiz [9:14 A.M.]".

## question_type mix (across the whole Part)
| question_type | approx % |
|---|---|
| detail | 35 |
| main_idea_purpose | 12 |
| inference | 18 |
| not_true | 8 |
| vocabulary_in_context | 7 |
| writer_intent (chat: "At 9:16 A.M., what does X mean when he writes, '...'?") | 5 |
| sentence_position ("In which of the positions marked [1]-[4] does the following sentence best belong?") | 5 |
| cross_reference (multi-passage only, 1-2 per set) | 10 |

## Spec
- Keys paraphrase the text.
- vocabulary_in_context: use a word with several meanings (cover, address, figure, run, issue). Put its most common meaning among the distractors. Format: "The word 'X' in paragraph N, line N, is closest in meaning to".
- cross_reference: impossible to answer from one passage alone. Record which passages are needed in "needs_passages".
- not_true: three options are stated in the text. The key is not stated or is contradicted.

## Output
{
  "set_id", "part": 7,
  "sets": [{
    "group_id": "<set_id>-G01",
    "passage_kind": "single|double|triple",
    "passages": [{"passage_type": "...", "title": "...", "body": "..."}],
    "items": [ ITEM with "question", "options", and "needs_passages": [1,2] ]
  }]
}
