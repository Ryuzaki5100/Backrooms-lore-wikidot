---
title: "CSS Snippets"
slug: "fragment:component:offset-timeline-2"
source_url: "https://backrooms-wiki.wikidot.com/fragment:component:offset-timeline-2"
type: "Meta"
wiki_tags: ["fragment"]
revision: 6
updated: "20 Feb 2025 20:34"
word_count: 191
image: "media/fragment-component-offset-timeline-2/database-fix.png"
aliases: ["CSS Snippets", "fragment:component:offset-timeline-2"]
---

# CSS Snippets

> [!abstract] CSS Snippets
> **Type:** Meta
> Updated 20 Feb 2025 · rev 6 · 1 min read
> **Tags:** `fragment`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/fragment:component:offset-timeline-2)

CSS Snippets

|  |
| --- |
| FoldUnfold  Table of Contents  Database Theme Fix  Always Uncollapsed |


Welcome to the super secret hideout of CSS Snippets for the component. Here you can find code made by other people to further customize this component. Good luck!

This offset is collaborative, you may add your own snippets by following the guide at the top of the page's source. Check with staff if you are unsure about how to do that. To access the page itself click [[fragment-component-offset-timeline-2|here]].

---

## Database Theme Fix

This code fixes color issues with the [[theme-database|database]] theme.
![[media/fragment-component-offset-timeline-2/database-fix.png|database-fix.png]]

<details>
<summary>+ Show Code</summary>

```
[[module css]]
.offset-timeline {
  --timeline-hover-background-color: var(--swatch-primary-darkest);
  --timeline-hover-border-color: var(--swatch-primary-darkest);
  --timeline-hover-text-color: var(--swatch-primary);
}
[[/module]]
```

</details>

---

## Always Uncollapsed

This code makes the component always open; even if you are not hovering over it.

<details>
<summary>+ Show Code</summary>

```
[[module css]]
div.offset-timeline {
  --clip-path: -100% -100%, -100% 100vh, 200% 100vh, 200% -100%;
}
[[/module]]
```

</details>



Congratulations! You have now mastered the component, have fun using it!

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/fragment:component:offset-timeline-2)
