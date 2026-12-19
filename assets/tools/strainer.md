# Strainer layers

Use a copy of [strainer.svg](strainer.svg) with its `0 0 560 365` viewBox. Keep the front layer above both inserts.

| Group | Clip | Purpose |
|---|---|---|
| `strainer-contents` | `strainer-interior` | Level surface inside the rim |
| `strainer-raised` | `strainer-front-cutoff` | Food or tools above the back rim and behind the near edge |

Place this sample in `strainer-contents`. The surface is illustrative and does not measure volume.

```svg
<ellipse cx="222" cy="168" rx="137" ry="49" fill="#d590e5" stroke="#213344" stroke-width="4"/>
```

For a heap, place the mound in `strainer-raised`, centered near (222, 145). Use the surface for drained solids. Leave the mesh open below.

Update the description for the finished scene. Give each inline copy unique IDs and update all references.
