---
title: "Aeternum Repositorium Theme"
slug: "theme:aeternum-repositorium"
source_url: "https://backrooms-wiki.wikidot.com/theme:aeternum-repositorium"
type: "Meta"
wiki_tags: ["goi-theme", "theme"]
rating: 18
revision: 37
updated: "02 Jul 2026 10:03"
word_count: 613
image: "media/theme-aeternum-repositorium/logo.png"
aliases: ["Aeternum Repositorium Theme", "theme:aeternum-repositorium"]
---

# Aeternum Repositorium Theme

> [!abstract] Aeternum Repositorium Theme
> **Type:** Meta · **Rating:** +18
> Updated 02 Jul 2026 · rev 37 · 3 min read
> **Tags:** `goi-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:aeternum-repositorium)

![[media/theme-aeternum-repositorium/logo.png|logo]]

**On any page:**
**[[include :backrooms-wiki:theme:aeternum-repositorium]]**

OVERVIEW

**Aeternum Repositorium** is [[theme-aeternum-repositorium|a remastered port]] of [[theme-eternal-repository-theme|the original Eternal Repository theme]] by [exotichive](https://www.wikidot.com/user:info/exotichive).

This port is designed to provide a modernized and more flexible visual framework, preserving the aesthetics of the original while improving it through **Basalt**’s streamlined design and updated CSS[^1]. It was developed as part of the **V for Valentin** team submission to the [[charcon2025|Characterization Contest of 2025]], specifically for the rewrite of [[the-eternal-repository|the Eternal Repository Hub]].

**Basalt** is an [aesthetic theme for the SCP Wiki](https://scp-wiki.wikidot.com/theme:basalt) by [Liryn](https://www.wikidot.com/user:info/liryn) and [Placeholder McD](https://www.wikidot.com/user:info/placeholder-mcd) functioning as an extension of **Bedrock**, a base theme created specifically for this project. Visit [Bedrock's wiki page](https://scp-wiki.wikidot.com/theme:bedrock) or its [home on GitHub](https://basalt-team.github.io/Basalt) for more info, including all of the CSS variables it offers.

SETTINGS

Add them to your [[include]] module to modify aspects of **Aeternum Repositorium**.

**[[include :backrooms-wiki:theme:aeternum-repositorium themesetting]]**

**[[include :backrooms-wiki:theme:aeternum-repositorium themesetting|another-themesetting]]**

All theme settings as of the current version:

- **wide=a**   Widens page
- **hidetitle=a**   Removes page title
- **centertitle=a**   Centers page title
- **oldlogo=a**   Applies the old Repository logo to the header
- **hideheadertitles=a**   Removes header titles
- **glowhr=a**   Replaces all horizontal rules with a glowing one

For example, this theme page uses the settings **wide=a** and **hidetitle=a**.

ELEMENTS

[[span class="st"]]   [[span class="specialtext"]]

[[span class="bt"]]   [[span class="bigtext"]]

**[[div class="blockquote"]]**

**[[div class="coolquote"]]**

**[[div class="notation"]]**

**[[div class="jotting"]]**

**[[div class="smallmodal"]]**

**[[div class="papernote"]]**

**[[div class="floatbox"]]**

**[[div class="floatbox right"]]**

**[[div class="document"]]**

**[[div class="darkdocument"]]**

**[[div class="directorate_memo"]]**

To create additional memos, include this in your CSS module and modify accordingly:

div.{MEMO NAME}_memo {
 --memo-heading: "{HEADER TEXT}";
 --memo-logo: url({IMAGE URL})
 --memo-color: {COLOR IN RGB};
}

<details>
<summary>Collapsible</summary>

[[collapsible show="Show" hide="Hide"]]
Text here
[[/collapsible]]

</details>

![[media/theme-aeternum-repositorium/logo.png|logo]]

*Image block.*

A horizontal rule can be created with 4+ hyphens "----" and extends across the whole page if it is not placed inside anything (eg. a blockquote)[^2].

---

Titles can be created by putting between one and six pluses "+" at the start of a line.

## First Title

### Second Title

#### Third Title

##### Fourth Title

###### Fifth Title

###### Sixth Title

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
<details>
<summary>This tab has a really long name for some odd reason. I wonder why? It is very strange.</summary>

This is a tab with footnote[^3]

</details>
<details>
<summary>Empty Tab</summary>

😎

</details>
<details>
<summary>Empty Tab</summary>

I miss when we could trust each other.

</details>

| This is a | table |
| --- | --- |
| You should know | how to make these |
| already | |
| But do you? | |

| .table1 |
| --- |
| Green |
| Green |
| Green |

![[media/theme-aeternum-repositorium/logo.png|logo]]

*.table1*

| .table2 |
| --- |
| Blue |
| Blue |
| Blue |

![[media/theme-aeternum-repositorium/logo.png|logo]]

*.table2*

| .table3 |
| --- |
| Yellow |
| Yellow |
| Yellow |

![[media/theme-aeternum-repositorium/logo.png|logo]]

*.table3*

| .table4 |
| --- |
| Orange |
| Orange |
| Orange |

![[media/theme-aeternum-repositorium/logo.png|logo]]

*.table4*

| .table5 |
| --- |
| Red |
| Red |
| Red |

![[media/theme-aeternum-repositorium/logo.png|logo]]

*.table5*

| .table6 |
| --- |
| Purple |
| Purple |
| Purple |

![[media/theme-aeternum-repositorium/logo.png|logo]]

*.table6*

Header font is **POPPINS**.
UI font is **SPLINE SANS**.
Body font is **INTER**.
Monospace font is **JETBRAINS MONO**.

### Footnotes

[^1]: 1 . It also just looks cooler and purple-er, or something.
[^2]: 2 . [[footnote]] Content [[/footnote]]
[^3]: 3 . This is another footnote.

<details>
<summary>Credits & license</summary>

Info [[include :backrooms-wiki:component:open cw=0]] change cw to 1 for cw [[include :backrooms-wiki:component:close]] Close

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:aeternum-repositorium)
