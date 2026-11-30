# Part 6: Text Completion

Write {{count_sets}} Part 6 texts (4 blanks each) for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains: {{domains}}.

## Format
A short text with 4 numbered blanks. Each blank has 4 options.

## Text types
email, memo, notice, short article or press release, advertisement, letter. Use a different type for each text.

## Spec
- 100-150 words per text.
- Per text: 2 grammar/word_form blanks, 1 vocabulary or connector blank, and EXACTLY 1 sentence_insertion blank.
- sentence_insertion: all 4 options are grammatical, complete sentences. Only one fits what comes before and after. Distractors are on a nearby topic but break the flow (association), contradict the text (contradiction), or use the wrong time frame (wrong_time).
- At least one blank per text needs context beyond its own sentence (e.g. the tense follows an earlier sentence).

## question_type
word_form | tense_voice_agreement | preposition | conjunction_connector | pronoun_determiner | vocabulary_collocation | sentence_insertion

## Output
{
  "set_id", "part": 6,
  "texts": [{
    "text_id": "<set_id>-T01",
    "text_type": "memo",
    "heading": "To: All staff ...",
    "body": "Text with [1] [2] [3] [4] marking the blanks",
    "items": [ ITEM x4 with "blank": 1-4 and "options" ]
  }]
}
