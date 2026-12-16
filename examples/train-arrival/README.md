# Where should the train shot start?

[Play or download the 12-second clip](train.mp4). Watch it once muted, then once with sound. Decide where you would cut in.

In the extracted source folder, give your agent this prompt. If your client requires attachments, attach `train.mp4` too.

```text
Read skills/family-travel-editor/SKILL.md.
Review examples/train-arrival/train.mp4 with sound.
Where would you start this shot, and why?
Give approximate times and tell me what you could see and hear.
Leave the files unchanged.
```

## One possible edit

| Clip time | What happens |
|---|---|
| 00:00–00:02 | Birds and a bell are audible over a wide view of the visitor center. |
| Around 00:02 | A horn sounds. The locomotive is still hard to pick out on the far left. |
| 00:06–00:08 | The front of the train emerges from behind the stone sign and moves across the building. |
| 00:10–00:12 | The bell continues as cars pass. The train is still moving when the excerpt ends. |

**For a scene about waiting, start near 00:01.** Give the birds a beat, let the horn draw attention to the tracks, then hold for the engine. Starting near 00:06 saves about five seconds and gives an immediate reveal. That could suit a fast travel montage, but it loses the anticipation.

These are editorial estimates on this excerpt. We inspected the picture at one sample per second, revisited 1.5–3.5 s at 5 fps and 5–8 s at 4 fps, and listened from 0 to 12 s using Video Understanding in Codex. The source description already mentioned a train. This is a worked example, not a blind recognition test. The [review guide](../../skills/family-travel-editor/references/video-review.md) explains how to handle missing sound or verify an exact trim.

## Source and changes

The US National Park Service credits [Cuyahoga Valley B-Roll (2021)](https://www.nps.gov/media/video/view.htm?id=EEB43DB9-65E3-488D-A07B-97CCA756C7DC) to NPS and identifies its unmarked NPS material as public domain. We used approximately 00:20.5–00:32.5 of the [480p file](https://www.nps.gov/nps-audiovideo/audiovideo/83a03877-2d05-4190-b9f2-8e6289426ac0480p.mp4), trimmed and transcoded to H.264 at 640 × 360 with the original scene sound re-encoded as AAC. No music or replacement effects were added. NPS does not endorse this project.

File SHA-256 is `a5d6092cbb62421e4bf6e2b6fa8c66742892284094b2225accde64fd4cc8b0d1`.
