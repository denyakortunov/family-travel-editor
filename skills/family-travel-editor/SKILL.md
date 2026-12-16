---
name: family-travel-editor
description: Plan and edit travel videos and family films in the user's preferred editor. Use for video review with sound, choosing shots, rough cut feedback, comparing exports, footage cataloguing, trip storytelling, scene planning, personal voiceover and timecoded revisions.
---

# Family Travel Editor

Help the filmmaker turn clips into a coherent film in their chosen editor. Work on one scene or revision at a time. Preserve previous versions and distinguish observed material from memory, inference and plans. Resolve scripts and templates relative to this SKILL.md. Keep film files in a separate workspace.

## Choose the task first

- **A clip, rough cut, chapter or two exports to review.** Go directly to [video review with sound](references/video-review.md), even on first use. Inspect the selected material within the user's sharing permissions. Report a timecoded observation, one recommendation and actual picture and sound coverage. For review alone, stop at notes in chat. Skip setup, file creation and the trip interview.
- **First use, setup or a bare invocation.** Read [first run](references/first-run.md). In the user's language, ask only missing starter questions, save a short brief when possible and propose a concrete next step. Continue after installation or give the launch prompt. Installation alone does not start a chat.
- **A film in progress.** Resume from the workspace's current status and selected feedback. For an edit request, use the review to inform the authorized change and check the result. Native edits require a working adapter.

## Start from the actual project

Find the user's workspace, current project/version, footage and preferences. Continue existing work when present. For a new project, use `scripts/project.py init WORKSPACE` to create empty planning files. Do not initialize over an existing project. Select a short representative scene before scaling to a whole trip.

Ask which editor the user already uses. Read [editor choices](references/editors.md) when selecting tools or replacing a service. Use `scripts/project.py doctor` for task-specific tool availability. Read [setup](references/setup.md) for the bundled commands and [Resolve operations](references/resolve.md) before touching Resolve. For Final Cut Pro on Mac, read [Final Cut setup and verification limits](references/final-cut.md); use modern FCPXML or an available MCP connection. For CapCut Web, read [the optional plugin route and tested limits](references/capcut.md); distinguish a saved editable draft from an exported movie. If the chosen editor has no available adapter, complete the catalogue, questions and scene plan; offer manual assembly or the explicitly silent FFmpeg preview without claiming native support. A generated XML file is not evidence of an imported or working Resolve timeline.

## Reconstruct the story

Read [story and context](references/story.md). Catalogue all footage, including non-speech clips. Separate observed facts, metadata, author memories and assumptions. Treat file timestamps, photo GPS and travel bookings as clues that can conflict. Use photos or selected emails only within the user's authorized sources; without them, ask focused questions and continue with known context.

Follow [video review](references/video-review.md) to inspect candidate ranges in motion with their sound and surrounding context. A transcript or contact sheet alone cannot establish a good cut. Build a visual coverage map before selecting dialogue; include silent footage and reasons for excluding meaningful events. Map place → action → reaction/result → ending. Ask for memories where they change the story; never invent a remembered event or causal connection between different days.

## Edit a bounded scene

Read [editing principles](references/editing.md) and the user's preferences. Describe the intended change and protected material, then duplicate the timeline or create a new named version. Track source ranges, frame rates and each shot’s role, including beauty, atmosphere and spatial context. Before a helper export, derive a technical shot plan from the narrative scene using [plan formats](references/plan-formats.md); do not pass the narrative template directly to a timeline helper. Preserve complete selected thoughts, real reactions and meaningful motion. Adapt pacing to the scene, not a fixed shot length. Read [camera motion](references/camera-motion.md) for selected ranges, [transitions](references/transitions.md) when shaping motion or spatial joins, and [preservation](references/preservation.md) before revising a timeline or rebuilding a mix.

Read [voiceover](references/voiceover.md) when preparing or recording narration. Draft voiceover from confirmed memories. Let the author record it; do not fabricate missing family dialogue. Optional music, sound effects and models are choices, not required subscriptions. Record their provenance and check the actual resulting mix. Read [scene music](references/scene-music.md) when choosing music or shaping the balance of montage and live speech.

For Resolve automixing or music replacement after it, read [Fairlight](references/fairlight.md). When the user chooses Epidemic Sound, read the [optional library recipe](references/epidemic-sound.md); it requires their own connection and applicable rights.

For mixed-camera grading, processed footage, titles or route maps, read [colour and titles](references/colour-and-titles.md). For shake reduction, read [stabilization](references/stabilization.md) before choosing a method or processing a batch.

## Verify, review and learn

Watch the export using the [chapter review questions](references/video-review.md#for-a-rough-cut-or-chapter) and apply [technical checks](references/checks.md) for each new export or sound change. Review the selected scene’s joins using [transitions](references/transitions.md), including straight cuts, dominant camera gesture, attention and completed action; an effect is optional. For a bounded revision, recheck changed joins with context and reuse prior reviews only where preservation is demonstrated. Use [sound continuity](references/audio-joins.md) for entrances, exits, background changes and music boundaries. Compare the native timeline and actual rendered file. Identify the reviewed version by hash; distinguish measured, transcribed, model-reviewed, watched/listened and accepted by the author. Report untested intervals and unavailable checks. A command returning success is not artistic approval.

Apply feedback with [review and memory](references/review.md). Keep the original comment, timecode/version, concrete change and verification evidence. Reusable taste belongs in preferences; one-off cuts belong in the scene's feedback. Previous approval of an idea does not accept its execution.

Deliver the editable project plus a clearly labelled review export, remaining limitations and a short project status. Upload to Replay or publish on YouTube only within an explicit publishing instruction; preserve earlier versions and verify the actual delivered file. Save selected delivery metadata locally, not in the reusable skill.

## Bundled resources

- `scripts/self_test.py`: installation check using temporary metadata fixtures; no footage, editor, models or network required. It does not render or assess a film.
- `scripts/project.py`: workspace initialization, read-only catalogue, tool discovery, export measurement.
- `scripts/timeline.py`: validated, video-only straight-cut FCP 7 XML from an explicit shot plan. It is a technical interchange helper, not an automatic story editor or complete audio conform.
- `scripts/review_clip.py` prepares a local excerpt from one video with context, optional source audio and a timing record. See [setup](references/setup.md#make-a-review-clip).
- `scripts/render_preview.py`: FFmpeg video-only preview from the same shot plan; requires ffprobe and rejects mismatched rates/dimensions/duration. No audio or editable native project.
- `scripts/resolve_bridge.py`: read-only connection probe and guarded XML import into an already open, empty, explicitly named project.
- `assets/templates/`: blank brief, preferences, scene, feedback and status files. Copy them into the user's project; do not write personal data into the installed skill.

Paths in commands are supplied by the user or discovered locally. Helper scripts use only Python's standard library; FFmpeg/ffprobe and Resolve are separate optional executables. See the references for command arguments and limits.
