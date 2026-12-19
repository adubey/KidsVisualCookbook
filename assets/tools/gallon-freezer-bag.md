# Gallon-size freezer bag layers

Use a copy of [gallon-freezer-bag.svg](gallon-freezer-bag.svg) with its `0 0 560 530` viewBox. Keep the front layer above both inserts.

| Group | Clip | Purpose |
|---|---|---|
| `gallon-freezer-bag-contents` | `gallon-freezer-bag-interior` | Fill visible through the front wall |
| `gallon-freezer-bag-raised` | `gallon-freezer-bag-front-cutoff` | Food or tools above the back rim and behind the near edge |

Place this sample in `gallon-freezer-bag-contents`. The surface is illustrative and does not measure volume.

```svg
<path d="M34 280h488V530H34Z" fill="#9750ba"/>
<ellipse cx="278" cy="280" rx="244" ry="24" fill="#d590e5" stroke="#213344" stroke-width="4"/>
```

For a heap, fill the body to the rim and place the mound in `gallon-freezer-bag-raised`, centered near (278, 83). Nest the pint bag inside the contents layer with `translate(42 63) scale(.86)`. Hide its shadow and close its zipper for a sealed scene.

Update the description for the finished scene. Give each inline copy unique IDs and update all references.

To show a sealed bag, hide `gallon-freezer-bag-open-back` and `gallon-freezer-bag-open-mouth` with `display="none"`. Leave the front zipper visible.
