# Family Travel Editor

**A free, open-source AI video editing skill for Codex and Claude Code.** Find the moments worth keeping in your travel footage, plan a family film and revise the cut in your own editor.

[**Download v0.5.0 with sample footage**](https://github.com/denyakortunov/family-travel-editor/releases/download/v0.5.0/family-travel-editor-source-v0.5.0.zip) | [What's new](docs/whats-new-v0.5.0.md) | [Watch the 1:45 overview](#watch-how-it-works)

## Start with one scene

Unzip the download and open the `family-travel-editor` folder in your agent. Try the included [12-second train clip](examples/train-arrival/train.mp4). In Codex, select GPT-6.3 Astra with [Video Understanding](https://help.openai.com/en/articles/20001708-analyze-uploaded-videos-with-video-understanding) if available. Attach the clip if your app needs it.

```text
Read skills/family-travel-editor/SKILL.md.
Review examples/train-arrival/train.mp4 with sound.
Where would you start this shot, and why?
Give approximate times and tell me what you could see and hear.
Leave the files unchanged.
```

**One possible answer** — Start near **00:01**. You hear a horn around **00:02**, while the engine is still hard to spot. By **00:06** it emerges from behind the sign. Cutting straight to the engine loses the few seconds when you’re looking for the train. [See the full review and source](examples/train-arrival/README.md).

**Starting with your own trip?** Try this even if you haven’t picked an editor or your agent can’t play video.

```text
Read skills/family-travel-editor/SKILL.md and help me plan my first scene.
Ask about my trip, my footage and what I want to remember.
Save a short brief in my film workspace and suggest the next step.
```

The skill works inside your agent. You still use your own video editor. Video and audio access depend on your setup. Your agent may upload a clip for analysis. Check that before sharing family footage. [Installation, updates and troubleshooting](docs/getting-started.md)

## Why I made this

I film our trips with a DJI Osmo Pocket 3 and drones. A family film usually takes me 20–30 hours to edit, so some trips sit on a drive for years.

One question changed how I looked at our mountain footage. Why had we gone there? We wanted a break from the heat in Singapore. That gave me three things to look for in the clips — sweaters, tea and a fireplace. Together, they could show why we went. [See how the memory becomes a scene plan](examples/memory-to-plan/README.md).

## Watch how it works

<a href="https://www.youtube.com/watch?v=FP_AA2khgtM">
  <img src="docs/video-overview.jpg" alt="Play the English overview of Family Travel Editor on YouTube" width="360">
</a>

[Watch on YouTube](https://www.youtube.com/watch?v=FP_AA2khgtM) (1:45, English)

## How it works

<a href="docs/workflow-technical-hd.png">
<img src="docs/workflow-technical-hd.svg" alt="Five steps from a folder of clips to a film. Recover the trip, shape the story and record narration, assemble in your editor, review a cut, then approve and export." width="100%">
</a>

[Explore the five steps](docs/from-footage-to-film.md) or [try a three-shot picture edit](examples/grand-canyon-sunset/README.md). The Grand Canyon example includes two silent cuts, 24 and 22 seconds long.

For a rough cut, ask where the story becomes hard to follow, which reaction ends early or whether the music covers a quiet reply. The [video review guide](skills/family-travel-editor/references/video-review.md) shows how to check those moments and compare versions. Save timecoded notes with the plan in your film workspace to resume in a new chat. Dropbox Replay is optional.

## Use your video editor

| Editor | What you can do |
|---|---|
| [Final Cut Pro on Mac](skills/family-travel-editor/references/final-cut.md) | Assemble an editable timeline with FCPXML. An MCP connection is optional. |
| [CapCut Web](skills/family-travel-editor/references/capcut.md) | Use the official plugin to assemble and revise a cloud draft, then finish the export in the Web editor. |
| [DaVinci Resolve](skills/family-travel-editor/references/resolve.md) | Prepare experimental video-only XML. Native import, playback and export still need verification. |
| [iMovie, Kdenlive or another editor](docs/manual-assembly.md) | Follow a shot list with source ranges, dialogue and sound cues. |

[Compare capabilities and limits](docs/capabilities.md)

<details>
<summary>Install permanently in Codex or another compatible agent</summary>

From the extracted repository root, run

```sh
python3 tools/install_skill.py --destination ~/.agents/skills
```

Open a new chat and invoke `$family-travel-editor`, or use the SKILL.md path printed by the installer. If you use `~/.codex/skills`, [update that copy](docs/getting-started.md#6-update-or-undo-an-update) to avoid duplicates.

Alternatively, use the [skills CLI](https://github.com/vercel-labs/skills) with Node.js and choose your agent when prompted.

```sh
npx skills add https://github.com/denyakortunov/family-travel-editor/tree/v0.5.0/skills/family-travel-editor
```

Keep the source ZIP for the examples. A skill-only installation omits them.

</details>

### Tools and budget

Planning in chat needs no paid editor. Your agent, editor and optional services have their own costs. Python 3.9+ runs the local helpers. FFmpeg and ffprobe can [prepare a short review clip with sound](skills/family-travel-editor/references/setup.md#make-a-review-clip) or render a separate [silent shot plan](examples/story-to-cut/README.md). Mixing, titles and direct editor control require suitable tools.

For sound work, see [Fairlight mix checks](skills/family-travel-editor/references/fairlight.md), [music and sound timing](skills/family-travel-editor/references/scene-music.md) and the [optional Epidemic Sound guide](skills/family-travel-editor/references/epidemic-sound.md).

## Help and privacy

The Python helpers run locally. Your agent and connected services have their own data policies. Keep family footage, credentials and private travel records out of public issues.

[Report a problem](https://github.com/denyakortunov/family-travel-editor/issues/new/choose) with the version, agent, editor and step where you got stuck. See [contributing](CONTRIBUTING.md), [validation](docs/validation.md), the [roadmap](docs/roadmap.md) and [release history](docs/release-notes.md).

An independent project by [Denis Kortunov](https://github.com/denyakortunov). Original code and instructions are [MIT licensed](LICENSE). See [third-party notices](THIRD_PARTY_NOTICES.md).
