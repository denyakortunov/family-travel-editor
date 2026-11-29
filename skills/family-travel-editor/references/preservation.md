# Preserve the work outside a revision

Before changing a timeline, save a named copy and record the allowed changes and protected material. Snapshot all picture/audio tracks, titles, maps, animations, effects, transitions, processing, levels, enable/mute state and source ranges. Include nested timelines and their internal transitions; a top-level clip list is insufficient when a compound changes.

Insertions ripple all linked material unless a replacement was requested. After editing, map old to new positions using the intended time shift. Investigate every unexplained removal, trim, source substitution, mute, level/processing change or altered composition. Resolve it before presenting the version as ready.

A full mix rebuild needs an inventory of all earlier sound components: dialogue, narration, music, atmosphere and individual effects. A file in the media pool or a muted clip does not establish that it reaches the master. Preserve processing when unpacking compounds. When reimporting a prepared master, verify that buses, normalization and limiting do not process it a second time; unity clip gain alone proves little.

Automixing may regroup tracks and change transitions or track/bus automation. Match sources and time ranges after reordering, and preserve the intended contrast between speech beds, pauses and leading music. Copying clip properties after a music replacement is not proof of equivalent processing. For the Resolve procedure, read [Fairlight](fairlight.md).

Compare the actual exports outside authorized changes with aligned time ranges. Matching PCM hashes/samples can prove audio identity; otherwise explain differences with appropriate codec tolerance. Check affected seams and adjacent context in playback. A present effect may still be inaudible beneath music: assess the requested result at comparable playback loudness.

For a ripple trim, split the comparison at the edit. Before it, compare the same timeline positions. After it, pair frames and audio using the exact shift at the timeline frame rate. Check chapter markers against their new scene starts. If the export reuses encoded media, compare aligned packet payloads over protected ranges and record the coverage. For re-encoded material, compare decoded pictures and each audio channel at aligned positions. Listen across the new seam. Report any sampled intervals and distinguish evidence for the stereo master from checks on individual tracks.

Save expected versus observed differences and the export hash. The bundled preview test checks a simple picture trim; it is not an automated all-track preservation system. Adapt inspection to the editor and state exactly what could be verified.
