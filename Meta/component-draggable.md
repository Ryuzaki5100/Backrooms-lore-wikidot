---
title: "Draggable"
slug: "component:draggable"
source_url: "https://backrooms-wiki.wikidot.com/component:draggable"
type: "Meta"
wiki_tags: ["aesthetic-component", "component"]
word_count: 210
aliases: ["Draggable", "component:draggable"]
---

# Draggable

> [!abstract] Draggable
> **Type:** Meta
> 1 min read
> **Tags:** `aesthetic-component` · `component`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/component:draggable)

W A R N I N G
**PLEASE DO NOT TOUCH THIS PAGE WITHOUT STAFF PERMISSION.**

**This is a template page used internally by the Backrooms Wiki.**

---

[Embedded media](https://backrooms-wiki.wikidot.com/component:draggable/html/37a10d8eeae88402891b492921ca0865e85feae9-2303584661395567014)

### How to use the DraggableDiv script:

###### - Create a html block

###### - Put the following code in it:

```
<script src="https://cdn.jsdelivr.net/npm/interactjs/dist/interact.min.js"></script>
<script src="https://backrooms-wiki.wdfiles.com/local--files/component%3Adraggable/draggableDiv.js"></script>
```

###### - Create a div that will be the container for the other divs to move into.

###### - Attribute the "draggable" class to the div that you want to drag around.

### Protip

###### The green div can't be moved left or right because it has a default width of 100% ! It needs to be modified !

The whole code of this example:

```
[[html]]

<style>
.block {
    width: 240px;
    min-height: 6.5em;
    margin: 1rem 0 0 1rem;
    background-color: pink;
    touch-action: none;
    user-select: none;
    transform: translate(0px, 0px);
    border: solid 2px;
    border-color: black;
    text-align: center;
}

.small {
width: max-content;
}

#drag_container {
background-color: yellow;
height: 500px;
}

</style>

<script src="https://cdn.jsdelivr.net/npm/interactjs/dist/interact.min.js"></script>
<script src="https://backrooms-sandbox.wdfiles.com/local--files/draggable/draggableDiv.js"></script>

<div id="drag_container">
<div class="draggable block">
I can be dragged around !
</div>
<div class="draggable small">
Me too !
</div>
<div class="draggable" style="background-color: lightgreen;">
I can't be moved left or right ?! <br> Why ? <br> There is trickery afoot.
</div>
</div>

[[/html]]
```

<details>
<summary>Author(s)</summary>

The creator of this module is Anonymous User.

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/component:draggable)
