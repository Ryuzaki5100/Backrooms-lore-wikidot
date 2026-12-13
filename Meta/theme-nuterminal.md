---
title: "NuTerminal"
slug: "theme:nuterminal"
source_url: "https://backrooms-wiki.wikidot.com/theme:nuterminal"
type: "Meta"
wiki_tags: ["site-theme", "theme"]
rating: 14
revision: 11
updated: "15 Jun 2024 21:34"
word_count: 580
image: "media/level-0/cc_lvl0.jpg"
aliases: ["NuTerminal", "theme:nuterminal"]
---

# NuTerminal

> [!abstract] NuTerminal
> **Type:** Meta · **Rating:** +14
> Updated 15 Jun 2024 · rev 11 · 3 min read
> **Tags:** `site-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:nuterminal)

This theme was created by [scutoid studios](https://www.wikidot.com/user:info/scutoid-studios). I wanted to make a dark theme that looks clean, has proper colours (like you'll still get white if you use --white-monochrome), and generally shows a good template for how dark-styled themes should be made on top of NuLiminal. **Edit: turns out it works with Hallprint so I'm leaving it like this.**

Pick some colours for --white-monochrome to --black-monochrome, add this theme's code in under those, and whatever dark-styled theme you're working on will be off to a really good start so you should try that if you want your theme techlit.

It's called 'NuTerminal', because when the site theme, Liminal, was originally being made, 'Terminal' was suggested as a name for a dark theme. I like it :3 it's a cool name !!

If you want to import this theme into your pages, use:

[[include :backrooms-wiki:theme:nuterminal]]

### Examples

![[media/level-0/cc_lvl0.jpg]]

*This is the Image Block component.*

A horizontal rule can be created with 5 hyphens "-----" and extends across the whole page if it's not placed inside anything (eg a blockquote). The lines separating sections of this document are horizontal rules!!

---

Titles can be created by putting between one and six plus "+" at the start of the line

<details>
<summary>+ Titles</summary>

## + aon

### ++ dó

#### +++ trí

##### ++++ ceathair

###### +++++ cúig

###### ++++++ sé

</details>

<details>
<summary>Tabulator</summary>

This is a tab view.

</details>
<details>
<summary>Tabulation</summary>

Hey look, more text here.

How quaint.

</details>
<details>
<summary>Long Tab</summary>

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

This is a long tab. It contains a lot of text.

</details>

> This is a blockquote, created by putting "> " at the start of each line.
> More text
>
> ---
>
> That's a horizontal rule
>
> > Nested blockquotes

| This is a | table |
| --- | --- |
| You should know | how to make these |
| already | |

[[div class="darkblock"]]

[[/div]]

[[div class="dark-styled-quote"]]

[[/div]]

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

[[div class="styled-quote"]]

[[/div]]

**To add a title which looks like a page title, use:**

[[div class="meta-title"]]

---

<details>
<summary>+ Theme Code</summary>

```
:root {
    /*=== S-CSS-P ===*/
    --theme-base: "black-highlighter";
    --theme-id: "nuterminal";
    --theme-name: "NuTerminal Theme";

    /*=== Colors ===*/

    --swatch-background: var(--black-monochrome);
    --swatch-primary: var(--light-gray-monochrome);
    --swatch-primary-darker: var(--dark-gray-monochrome);
    --swatch-primary-darkest: var(--dark-gray-monochrome);
    --swatch-border-color: var(--white-monochrome);

    --swatch-text-dark: var(--black-monochrome);
    --swatch-text-light: var(--white-monochrome);
    --swatch-text-general: var(--swatch-text-light);
    --swatch-important-text: var(--pale-accent);

    --swatch-menubg-color: var(--dark-gray-monochrome);
    --swatch-menubg-light-color: var(--light-gray-monochrome);
    --swatch-menubg-medium-color: var(--gray-monochrome);
    --swatch-menubg-medium-dark-color: var(--gray-monochrome);
    --swatch-menubg-dark-color: var(--dark-gray-monochrome);
    --swatch-menubg-black-color: var(--black-monochrome);
    --swatch-menubg-hover-color: var(--gray-monochrome);

    --swatch-menutxt-dark-color: var(--black-monochrome);
    --swatch-menutxt-light-color: var(--white-monochrome);
    --swatch-menutxt-general-color: var(--swatch-menutxt-light-color);
    --sideblock-heading-text-color: var(--swatch-menutxt-general-color);

    --swatch-secondary-color: var(--gray-monochrome);
    --swatch-tertiary-color: var(--pale-gray-monochrome);
    --swatch-alternate-color: var(--gray-monochrome);

    --swatch-text-secondary-color: var(--white-monochrome);
    --swatch-text-tertiary-color: var(--white-monochrome);
}

#page-content .licensebox .collapsible-block-link {
  color: rgb(255, 255, 255);
}
```

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:nuterminal)
