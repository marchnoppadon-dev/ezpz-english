# Part 4: Talks

Write {{count_sets}} Part 4 talk sets (3 questions each) for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains: {{domains}}.

## Format
One speaker, heard once. Three printed questions with four printed options each.

## Talk-type mix (per 10 sets)
telephone_message 2, announcement 2, broadcast_news 1-2, advertisement 1, tour_guide 1, meeting_excerpt 1-2, speaker_introduction 1

## Spec
- 100-160 words, about 40-60 seconds when spoken.
- Structure: greeting or identity → why the speaker is talking → 2-3 details → what the listeners are asked to do (often the answer to Q3).
- 2-3 sets include a GRAPHIC. 2-3 questions ask about IMPLIED MEANING.
- Typical questions: "Who most likely is the speaker?", "Why is the speaker calling?", "What are listeners asked to do?", "What will happen next week?"
- Keys paraphrase the audio.

## question_type
speaker_or_audience | purpose | detail | next_action_request | implied_meaning | graphic

## Output
{
  "set_id", "part": 4,
  "talks": [{
    "talk_id": "<set_id>-T01", "talk_type": "telephone_message", "domain": "...",
    "speaker": {"gender": "F", "accent": "UK"},
    "script": ["1-2 sentences", "1-2 sentences", ...],   // chunks are used for transcript highlighting
    "graphic": null | {"type": "table|schedule|floor_plan|chart|price_list", "title": "...", "columns": [...], "rows": [[...]]},
    "items": [ ITEM x3 with "question" and "options" ]
  }]
}
Implied-meaning questions must quote a line that appears word for word in the script.
