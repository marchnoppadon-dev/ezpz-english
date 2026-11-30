# Part 1: Photographs

Write {{count}} Part 1 items for set {{set_id}}. Difficulty mix: {{difficulty_mix}}. Domains to use: {{domains}}.

## Format
One photo, four spoken statements (A-D), nothing printed. The test taker picks the statement that best describes the photo.

## Photo mix (per 6 items)
- 2 single person doing an action
- 2 two or more people
- 2 objects or scene, no people

## Spec
- Statements are 6-12 words. Use present progressive, present perfect passive ("have been stacked"), "There is/are", and position phrases.
- Easy items describe an obvious action. Hard items use passives, object positions and the "is being" vs "has been" contrast.
- Every distractor is wrong for a visible reason: wrong action, an object that is not in the photo, or the "being" trap (a still scene described as an action in progress).
- The key paraphrases what is visible (barcode becomes "label", box becomes "package").

## question_type
person_action | people_action | object_state | object_position

## Extra fields per item
"photo_brief": English. Describe who is in the photo, what they are doing, 2-3 main objects and their positions. It must be specific enough to shoot or generate the photo.
"statements": {"A": "...", "B": "...", "C": "...", "D": "..."}
"accent": "US" | "UK" | "AU" | "CA"
