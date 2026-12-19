# Heatproof pitcher layers

Use a copy of [heatproof-pitcher.svg](heatproof-pitcher.svg) with its `0 0 560 480` viewBox. Keep the front layer above both inserts.

| Group | Clip | Purpose |
|---|---|---|
| `heatproof-pitcher-contents` | `heatproof-pitcher-interior` | Fill visible through the front wall |
| `heatproof-pitcher-raised` | `heatproof-pitcher-front-cutoff` | Food or tools above the back rim and behind the near edge |

Place this sample in `heatproof-pitcher-contents`. The surface is illustrative and does not measure volume.

```svg
<path d="M49 244h388V480H49Z" fill="#9750ba"/>
<ellipse cx="243" cy="244" rx="194" ry="39" fill="#d590e5" stroke="#213344" stroke-width="4"/>
```

For a heap, fill the body to the rim and place the mound in `heatproof-pitcher-raised`, centered near (243, 80). Keep the handle on the right when tipping the spout to the left.

Update the description for the finished scene. Give each inline copy unique IDs and update all references.
