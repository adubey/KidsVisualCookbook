# Mixing bowl layers

In a copy of [bowl.svg](bowl.svg), insert your artwork inside the empty SVG group with the matching ID. Both groups keep the front rim visible.

| Layer | Purpose |
|---|---|
| `bowl-contents` | Liquids, batter and other level fillings |
| `bowl-raised` | Heaped ingredients or utensils extending above the rim |

Use the bowl’s `0 0 560 400` viewBox coordinates. For a level surface, place this ellipse inside `bowl-contents`. It shows where the food sits and does not represent a measured quantity.

```svg
<ellipse cx="276" cy="166" rx="203" ry="67" fill="#ffda72"/>
```

The `bowl-raised` group sits above `bowl-contents` and can cross the back rim. Keep raised artwork between x = 46 and x = 505 and within the top of the canvas. Update the SVG description to match the finished scene.
