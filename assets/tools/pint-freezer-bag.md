# Pint-size freezer bag layers

Use a copy of [pint-freezer-bag.svg](pint-freezer-bag.svg) with its `0 0 560 530` viewBox. Keep the front layer above both inserts.

| Group | Clip | Purpose |
|---|---|---|
| `pint-freezer-bag-contents` | `pint-freezer-bag-interior` | Fill visible through the front wall |
| `pint-freezer-bag-raised` | `pint-freezer-bag-front-cutoff` | Food or tools above the back rim and behind the near edge |

Place this sample in `pint-freezer-bag-contents`. The surface is illustrative and does not measure volume.

```svg
<path d="M105 274h346V530H105Z" fill="#9750ba"/>
<ellipse cx="278" cy="274" rx="173" ry="24" fill="#d590e5" stroke="#213344" stroke-width="4"/>
```

For a heap, fill the body to the rim and place the mound in `pint-freezer-bag-raised`, centered near (278, 149). Keep the same canvas scale as the gallon bag for side-by-side comparisons.

Update the description for the finished scene. Give each inline copy unique IDs and update all references.

To show a sealed bag, hide `pint-freezer-bag-open-back` and `pint-freezer-bag-open-mouth` with `display="none"`. Leave the front zipper visible.
