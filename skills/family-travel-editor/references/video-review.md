# Watch a clip or review a cut with sound

Use this for shot selection, a review of one clip, a rough cut or a chapter, and comparisons between exports. For a review request, give the decision first and stop at notes. Leave all files and timelines alone unless the user asked to save, extract or edit.

## Establish what you can inspect

Use the selected file and version. Check the duration, time origin and audio streams when available. Respect the user's processing boundary. Even opening a local path in a viewing tool can upload it. For local-only material, use verified local tools or explain which checks remain open. Limit any permitted transfer to the selected material.

In Codex with [GPT-6.3 Astra and Video Understanding](https://help.openai.com/en/articles/20001708-analyze-uploaded-videos-with-video-understanding) available, inspect the actual clip with frames and audio together. Check what the tool returned. Other agents can follow the same procedure with their own viewing and listening tools. The skill supplies no model. A catalogue, thumbnails or transcript alone support a preliminary plan. They cannot establish what a pause feels like.

## Watch before diagnosing

1. **Take a first look.** When possible, watch before reading the intended cut, transcript or previous verdict. Ask a neutral question such as “What happens, what do you hear, and where does your attention go?” If you already know the concern, say so when it matters. Follow the action through its result and the actual ending. Note off-screen sounds, a response after the last word, or a change of room tone. Leave an uncertain speaker unidentified.
2. **Find the decision.** Give approximate times on the named file. Separate what you saw and heard from the interpretation. Recommend one cut, one change in sound, or a deliberate hold. Name what the alternative would lose. Never infer words from a moving mouth.
3. **Look closer.** Revisit a short window at higher sampling density before judging fast motion, text, a reaction or a join. Include the lead-in and tail on both sides. Compare with the longer original when the excerpt ends mid-action. Consult the plan, transcript and author feedback now. Test an alternative explanation before moving a cut.
4. **Verify what matters.** For an exact trim, check decoded frames and source timestamps in the editor, especially with variable frame rates. For a click, brief dropout or sync offset, compare the waveform and picture at the event, then play it back. A sampled review can miss or misplace short events. Follow [export checks](checks.md) and [sound joins](audio-joins.md).

If the viewing tool returned pictures without sound, check the stream list. Distinguish **no audio stream**, **audio unavailable to the reviewer**, **silence heard in a specific interval** and **speech too faint to identify**. Request the missing audio separately when supported and align its time origin. Continue with the evidence available. Never supply imagined ambience or call an unavailable track silent.

## For a rough cut or chapter

Watch in order. Use overlapping windows for long files and follow page cursors through the end. Recheck joins across window and chapter boundaries in the assembled export. A selection of highlights supports a partial review only. Use these eight questions to locate the most consequential note. Report the useful findings, without requiring eight separate reports.

| Check | Question |
|---|---|
| Story | What changed between the opening and the last shot? |
| Picture | With the sound muted, where are we and what draws the eye? |
| Sound | Which quiet reply, ambient change or off-screen cue changes the scene? |
| People | Did a reaction finish after the line? Who else matters here? |
| Variety | Does a repeated view add information or delay the next event? |
| Music and rhythm | Does the music obscure a word, compete with a pause or help the cut? |
| Movement | Does the eye follow the action through the join? |
| Alternative | What would you change first, what would that cost, and when would you keep this version? |

For two mixes, align the same words and compare at similar speech level. Listen through the pauses as well. For example, if rain surges forward in one pause, describe the difference and its effect on the conversation. If both speech processing and ambience changed, isolate them before attributing the cause.

## Return a decision the editor can use

- **File, version and approximate range** — What changes on screen and in sound.
- **Keep or change** — The proposed edit, its cost and the moment to protect.
- **Evidence** — Actual picture samples and audio intervals, gaps, uncertainty and the next check.

Keep source time, excerpt time and timeline time distinct. Record sample rate for the picture, returned ranges for each medium, tool/mode and unresolved gaps. If saving a review, include the export hash when accessible. A complete audio pass can accompany sparse picture samples. Label that difference.

When a revision is authorized, work on a copy. Play the new export across both joins, compare the protected action and sound with the previous version and recheck the affected sequence in context. Reuse earlier results only for demonstrably unchanged material with a verified time mapping. Leave approval to the filmmaker.

For a short local excerpt with context, see [setup](setup.md#make-a-review-clip). Keep the original for precise timing.
