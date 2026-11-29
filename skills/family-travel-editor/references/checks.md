# Evidence and export checks

Identify the exact export, SHA-256, duration and reviewed coverage. Inspect selected action and transitions in motion, not just contact sheets. Check all visible layers for repeated source ranges and repeated story content; a numerical duplicate detector cannot decide narrative necessity.

When two edited shots might reuse footage, record both timeline ranges and compare their source in/out points, including nested clips. A punch-in can hide an overlap in a thumbnail search. Align a distinctive landmark across several frames of the suspected overlap and check whether the subject and camera follow the same motion. Inspect the full shot around each match. Keep a deliberate reprise when it earns its place. If replacing one occurrence, protect the dialogue or musical cue that motivated the other.

For speech, compare source and exported boundaries with surrounding context. Independent ASR families can reveal disagreement; variants within one family are not independent evidence. Empty ASR does not prove absence of speech or vocals. VAD detects activity, not a complete thought. Keep quiet answers and meaningful reactions.

Measure complete output decoding, loudness, peaks, channel configuration and mono compatibility where available. Investigate music entry/exit, new narration, discontinuities and source-to-output sync. Set delivery targets for the film; do not reuse another family's numeric target as a universal standard. `project.py measure` logs decoding, black/freeze detection and loudnorm measurements; stereo correlation and speech completeness need separate checks.

After automixing or replacing processed music, compare the real export with the previous mix at matched playback loudness and check relative musical contrasts; see [Fairlight](fairlight.md) for Resolve. For object effects, verify picture contact against the sound's actual attack and exported position using [scene music](scene-music.md). Clip counts, file start times and gain values alone do not establish either result.

Prefer available local checks; no cloud reviewer is required. Whisper, GigaAM and Silero are optional speech tools, not bundled dependencies. Use audio models only for tasks they pass on controls: known silence, tone, speech, music, mixed speech/music and deliberately added clicks or clipping. A model that describes music well may still miss distortion or invent voices. Ask neutral questions, record versions/prompts and check findings against the signal. Do not repeat a failed tool without a concrete new reason.

The originating project retired Gemini review on 29 October 2026. Historical diagrams do not require reconnecting it. This is not a universal prohibition for other filmmakers: follow their explicit service choices. If reliable acoustic analysis or direct listening is unavailable, record the specific unverified aspect. ASR and peaks do not close it; never invent PASS. Music-only vocal checks and full mixed-export checks answer different questions.

Inspect the full stereo master and the encoded delivery: L/R balance, correlation, mono sum, levels, quiet replies, transients and seams. Do not infer that a whole clip needs amplification from low integrated loudness over long pauses. Compare suspect processing with the source at matched loudness before moving sync. These checks require tools beyond the bundled measurement helper.

Reuse results by source hash + range + processing/level + model/mode/prompt + coverage. Unchanged music does not prove an unchanged mix. Changed duration or levels require checking the new mix; identical PCM can support reuse with evidence and a new time mapping. Editorial text review is not listening.

Before delivery, compare all changes to the allowed scope, including atmosphere, titles, SFX and downstream ripple. Distinguish technical checks, sampled visual review, full viewing/listening and human acceptance. Preserve the previous version and report limitations with the exact exported file.

Include a deliberate pass over the new sound joins, not only integrated loudness or digital-silence detection; use [sound continuity](audio-joins.md). For effects, record the outgoing, effect and incoming directions separately using [transition verification](transitions.md). If user feedback contradicts a previous pass, reopen the affected check on the specified version. Preserve the old evidence as history and mark the contradicted conclusion as superseded; do not use it to dismiss the observation.

When using forced alignment, supply an independently checked transcript and retain the audio excerpt's source offset and frame-rate mapping. Zero-length, reversed or out-of-range word intervals need review. Plausible timestamps do not prove correct words or a complete thought, and alignment is not a substitute for acoustic review. Alignment tools are optional and not bundled.
