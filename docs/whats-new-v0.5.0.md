# v0.5.0 — Watch the shot with sound before you cut

The train is easy to see six seconds into the [sample clip](https://github.com/denyakortunov/family-travel-editor/blob/v0.5.0/examples/train-arrival/train.mp4). The first horn sounds about four seconds earlier. Which moment would you keep?

Family Travel Editor can now take a single clip or rough cut straight to a **timecoded review**. In Codex with [GPT-6.3 Astra and Video Understanding](https://help.openai.com/en/articles/20001708-analyze-uploaded-videos-with-video-understanding), the agent can follow movement and sound together and take a closer look at a specific moment.

## What changes in an edit

- **Start with one shot.** Ask where to cut in. Get a suggested time, the picture and sound behind the choice, and what a shorter cut would lose. A review leaves your edit alone.
- **Check a whole scene.** Follow a reaction past the last word, listen for music masking a quiet answer and see whether the ending lands. Revisit both sides of a cut and compare the revised export with the original.
- **Share less footage.** The optional [local clip tool](https://github.com/denyakortunov/family-travel-editor/blob/v0.5.0/skills/family-travel-editor/references/setup.md#make-a-review-clip) prepares an excerpt with surrounding context and a source-time reference. You decide what to send.

## Try it on the included footage

[Download the source ZIP](https://github.com/denyakortunov/family-travel-editor/releases/download/v0.5.0/family-travel-editor-source-v0.5.0.zip), unzip it and open the folder in your agent. Attach `examples/train-arrival/train.mp4` if needed.

```text
Read skills/family-travel-editor/SKILL.md.
Review examples/train-arrival/train.mp4 with sound.
Where would you start this shot, and why?
Give approximate times and tell me what you could see and hear.
Leave the files unchanged.
```

[Compare your answer with the worked example](https://github.com/denyakortunov/family-travel-editor/blob/v0.5.0/examples/train-arrival/README.md). The clip comes from the US National Park Service.

Video access depends on the agent and account. The skill includes no model. The review reports gaps in picture or sound. Verify exact frames and sync in your editor. Planning still works without video access, and existing film workspaces need no migration.

[Update an existing installation](https://github.com/denyakortunov/family-travel-editor/blob/v0.5.0/docs/getting-started.md#6-update-or-undo-an-update) or [read the review procedure](https://github.com/denyakortunov/family-travel-editor/blob/v0.5.0/skills/family-travel-editor/references/video-review.md).
