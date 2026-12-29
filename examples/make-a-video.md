# Make a video

The video skills each do one job. The trick is picking the apt
one instead of loading all twelve.

You say:

> Make a 30 second vertical clip. A courier crosses a night
> market, delivers a parcel, rain throughout.

What happens:

- `video-production` runs the whole job. Intake first, then
  the gates in order: plan, rights and budget, per-clip,
  assembly, delivery.
- `story-and-shots` turns the idea into beats with timings.
- `cinematic-direction` picks the camera size, the one move per
  shot, and names the light source.
- `character-consistency` freezes the courier's description and
  sheet. For text-to-video shots it is pasted word for word
  into every prompt. For image-to-video, the reference image
  carries the identity, and the prompt adds motion plus
  Preserve notes instead of redescribing the face.
- `video-prompt-craft` writes the shot spec. If Muse Video 2 is
  the backend, `muse-video-2` adds its rules: state the duration,
  quote dialogue once, price the clip before generating.
- `video-qa` watches each clip end to end, with sound, then
  checks frames, joins and the last two seconds before anyone
  calls it done.
- `assembly-and-delivery` stitches, subtitles and exports at
  native size. No upscale dressed up as quality.

Other jobs, other skills. Editing footage you already have goes
to `editing-existing-footage`, consent record first. Choosing
between Veo, Kling, Runway and the rest goes to
`model-adapters`, with honest per-second costs. Veo through
Google Flow has its own skill, `muse-google-veo-web`. Dialogue
and voice work lives in `dialogue-and-audio`.
