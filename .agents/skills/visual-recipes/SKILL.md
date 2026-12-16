---
name: visual-recipes
description: Create or revise illustrated recipes for a preschooler cooking with a grown-up. Use for visual recipes, picture cookbooks, child-friendly cooking diagrams, showing quantities with measuring tools, and printable recipe pages for nonreaders.
---

# Visual Recipes

Design for a four-year-old who follows pictures with a grown-up. Give the child a way to point to what to get, how much to use, what to do next, and when the adult takes over. Give the adult enough text on the page to cook without the chat.

## Keep people private

Use only food, utensils, motion lines and symbols in the artwork. Keep names, likenesses, photos, personal details and private prompts out of the files and their metadata. Use a visible “Grown-up only” label and a hot-pan or other relevant warning symbol for adult steps.

## Establish the recipe

- Work on one recipe at a time by default. Preserve the user's recipe, batch size, units, and approved edits. For a named mix, identify the exact variety and use the supplied package directions or verify the relevant batch. Resolve consequential ambiguity before illustrating. State any remaining assumptions separately.
- List each ingredient, exact amount, tool, destination, and step where it enters. Track divided quantities, optional toppings and pan preparation separately. Check that all portions sum to the intended total.
- Sketch the dependencies before laying out the page. Identify what goes into each bowl, what happens to it, and which result the next step uses.

## Show the quantity in the ingredient list

Give each ingredient its own space. Stack the recognizable source, the portion to use, and a legible caption with the amount, unit and ingredient. Put the portion **directly beneath the package in the same ingredient space**. Make the measure at least as prominent as the package. Keep it visible before the first action. A child should be able to match the picture to the portion without reading a fraction.

| Ingredient | What to draw |
| --- | --- |
| Mix, flour or liquid | Show the actual contents in a clear graduated measure. Draw a level surface, legible scale with neighboring values, bold target line, and arrow touching that line. Include graduations for water too. |
| Small spoon amounts | Draw the actual size of measuring spoon with the amount on its handle. Show two separate level teaspoons for 2 tsp. Distinguish tsp from tbsp. |
| Countable items | Draw exactly the number to use, individually countable. For half a banana, emphasize the half that goes in. |
| Other measures | For ⅓ cup show one labeled ⅓-cup scoop filled level. For grams show the portion on a tared scale with the correct reading. Have the adult select or check the tool. |

Keep one unambiguous representation of each amount. If using repeated scoops, show one per addition and the total in text. Avoid illustrating the same portion twice as if both should be added. Show an entire package going into the bowl only when the recipe uses all of it.

For precise jug diagrams, run the bundled Python 3 helper from the skill directory with an output path in the working folder. It accepts exact multiples of ¼ cup through 2 cups and the styles dry, water, or milk. Use a different suitable tool for other quantities. Never round to fit.

```sh
python3 scripts/measure.py 7/4 dry mix recipe-mix.svg
python3 scripts/measure.py 1 water water recipe-water.svg
```

Place the SVG as a complete measurement illustration under the source. Preserve its proportions. Use a renderer that supports fractions. Inspect the exported result.

## Draw the actions and connections

- Show the action itself. Draw the tool moving, the ingredient entering its destination, and a visible result where useful. Pair it with a short verb caption such as “Whisk water + egg.” Show the measured portion leaving the same recognizable tool pictured above. Keep the container, contents, and handle consistent across panels. Reinforce color with silhouettes, marks or symbols.
- Use numbered panels in reading order for a simple sequence. For independent preparations, use parallel lanes that merge like a recipe table or a branching diagram. In a scratch batter, send dry ingredients into one bowl and wet into another. Join the paths exactly where the wet bowl tips into the dry bowl. Use one onward path for the batter. Avoid crossing arrows, false joins, and a separate extra bowl that might suggest a third mixture.
- Illustrate supervised tasks using the tools in motion. Reserve heat, sharp tools and other hazardous steps for the grown-up. Mark the handoff at the first such step. Show the finished dish. Never suggest tasting raw batter.
- Put adult instructions next to the relevant scene or in a short footer. Include necessary preparation, heat, portion per serving or pan, timing, and doneness cues as applicable. Keep essential details on the recipe itself.

## Use the cookbook defaults

Inspect [the pancake page](../../../recipes/trader-joes-buttermilk-pancakes/preview.jpg) for visual continuity. Treat its colors, utensils and layout as defaults that can change. Use the recipe as the authority for amounts and verify scales independently.

- Favor warm, clear cartoons on white, dark outlines, teal borders and bowls, yellow headings, bold numbers, and red target arrows. Leave breathing room. Use consistent symbols for who does each step.
- In the pancake example, place the closed box above a red-handled jug of 1¾ cups mix. Show a blue-handled jug of 1 cup water and one egg separately. Whisk egg and water, pour from the red jug, stir gently, then show a hot pan and spatula flipping a pancake under the grown-up label. Never pour from the box in this example.
- Create finished illustrations and a printable US Letter portrait PDF by default. Use illustration tools for scenes and precise typesetting or diagrams for measurements. Keep all meaningful content at least ½ inch inside the page edges. Allow multiple pages before shrinking essential details. Repeat the relevant bowl or tool at page turns and continue step numbers.
- On revisions, start from the selected or latest approved artwork. Change only what was requested and check for unintended changes. When only print size changes, place the artwork proportionally on the requested paper without redrawing it.

## Check the result before delivery

1. **Cover the words.** Trace the pictures. Can the child point to the portion, match the tool, follow each transfer, and identify the adult's turn? Fix any picture that suggests emptying a package by mistake.
2. **Read as a parent.** Compare every count, fraction, unit, arrow, tick, fill height, action and adult instruction with the recipe. For a straight two-cup jug, 1 cup is halfway and 1¾ is seven eighths of the distance from zero to the 2-cup mark. Check every branch reaches the intended step.
3. **Inspect the final file.** Render each page. Check dimensions (612 × 792 points for portrait Letter), margins, contrast, fraction glyphs and legibility at print size. Correct defects and recheck. Deliver the finished file and any requested preview.
