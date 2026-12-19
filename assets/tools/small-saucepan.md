# Small saucepan layers

Use a copy of [small-saucepan.svg](small-saucepan.svg) with its `0 0 560 390` viewBox. Keep the front layer above both inserts.

| Group | Clip | Purpose |
|---|---|---|
| `small-saucepan-contents` | `small-saucepan-interior` | Level surface inside the rim |
| `small-saucepan-raised` | `small-saucepan-front-cutoff` | Food or tools above the back rim and behind the near edge |

Place this sample in `small-saucepan-contents`. The surface is illustrative and does not measure volume.

```svg
<ellipse cx="194" cy="162" rx="143" ry="54" fill="#d590e5" stroke="#213344" stroke-width="4"/>
```

For a heap, place the mound in `small-saucepan-raised`, centered near (194, 130).

Update the description for the finished scene. Give each inline copy unique IDs and update all references.
