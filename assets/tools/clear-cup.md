# Clear cup layers

Use a copy of [clear-cup.svg](clear-cup.svg) with its `0 0 560 470` viewBox. Keep the front layer above both inserts.

| Group | Clip | Purpose |
|---|---|---|
| `clear-cup-contents` | `clear-cup-interior` | Fill visible through the front wall |
| `clear-cup-raised` | `clear-cup-front-cutoff` | Food or tools above the back rim and behind the near edge |

Place this sample in `clear-cup-contents`. The surface is illustrative and does not measure volume.

```svg
<path d="M104 230h350V470H104Z" fill="#9750ba"/>
<ellipse cx="279" cy="230" rx="175" ry="46" fill="#d590e5" stroke="#213344" stroke-width="4"/>
```

For a heap, fill the body to the rim and place the mound in `clear-cup-raised`, centered near (279, 93). Use two copies for the lemonade. Give each drink its own fill color.

Update the description for the finished scene. Give each inline copy unique IDs and update all references.
