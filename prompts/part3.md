# Part 3: Conversations

Write {{count_sets}} Part 3 conversation sets (3 questions each) for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains: {{domains}}.

## Format
A conversation is heard once. Three printed questions with four printed options each.

## Spec per conversation
- 4-8 turns, 80-130 words, about 30-45 seconds when spoken.
- Out of 13 sets: 2 have THREE speakers, 3 include a GRAPHIC, and 2-3 questions ask about IMPLIED MEANING.
- Question order follows the order of the audio:
  Q1 gist (topic, location or speaker's job) → Q2 detail (problem or reason) → Q3 what next, suggestion or request.
- Every key paraphrases the audio. Use wrong_speaker, repeated_word and mentioned_not_answer distractors.
- Graphic questions start with "Look at the graphic." They can only be answered by combining audio with the graphic. All options are entries from the graphic, and the audio never says the answer directly (e.g. audio "the room right next to the elevator" + floor plan → "Room 204").
- Implied-meaning questions: "What does the man imply when he says, '...'?" The quoted line must be ambiguous out of context.

## question_type
gist | detail | reason_problem | next_action | suggestion_request | implied_meaning | graphic

## Output
Each SET is an object holding its 3 items:
{
  "conv_id": "<set_id>-C01",
  "speakers": [{"label": "W", "gender": "F", "accent": "UK"}, {"label": "M", "gender": "M", "accent": "US"}],
  "script": [{"speaker": "W", "text": "..."}, ...],
  "graphic": null | {"type": "table|schedule|floor_plan|chart|price_list", "title": "...", "data": ...},
  "items": [ ITEM x3 ]   // ITEM has "question" and "options": {"A".."D"}
}
Top level: {"set_id", "part": 3, "conversations": [ ... ]}
