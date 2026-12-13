---
title: "Decay"
slug: "theme:decay"
source_url: "https://backrooms-wiki.wikidot.com/theme:decay"
type: "Meta"
wiki_tags: ["_legacy_theme", "canon-theme", "theme"]
rating: 30
revision: 28
updated: "14 Oct 2023 17:50"
word_count: 1275
image: "media/decay-theme-wip-sandbox/lmao.png"
aliases: ["Decay", "theme:decay"]
---

# Decay

> [!abstract] Decay
> **Type:** Meta · **Rating:** +30
> Updated 14 Oct 2023 · rev 28 · 6 min read
> **Tags:** `canon-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:decay)

If (for some reason) you want to put this theme in your work, simply paste the text below at the top of the page.

[[include :backrooms-wiki:theme:decay]]

## holy shit backroom die???

![[media/decay-theme-wip-sandbox/lmao.png]]

*Your expansion privileges. Hand 'em over.*

A horizontal rule can be created with 5 hyphens "-----" and extends across the whole page if it's not placed inside anything (ex: a blockquote). The lines separating sections of this page are horizontal rules.

---

Titles can be created by putting between one and six "+" at the start of the line.

<details>
<summary>+ Titles</summary>

## First Title

### Second Title

#### Third Title

##### Fourth Title

###### Fifth Title

###### Sixth Title

</details>

---

<details>
<summary>Tabview</summary>

This is a tab view. Use these in your sandboxes pls.

</details>
<details>
<summary>TabTwo</summary>

Bababooey

poggies

</details>
<details>
<summary>Long Boi</summary>

This is a long tab. It contains a lot of text.[^1]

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

Long Decline is over

</details>
<details>
<summary>NYYOOOOOOOOOOMMMMM NYYEEEEEE VROOOOOOOOOO-OOOOOMMMM *COUGH*</summary>

*INCOHERENT SCREAMING*

</details>
<details>
<summary>Example Tab</summary>

> [!quote] Excerpt
> discord light mode

discord dark mode

</details>
<details>
<summary>Another Tab</summary>

> Oo, ee,
>
> > Oo aa aa
> >
> > > Ting, tang,
> > >
> > > > Walabalabangbang

</details>
<details>
<summary>And Another Tab</summary>

> Woah
> Big one…

</details>
<details>
<summary>One More Tab</summary>

ويكي الغرفة الخلفية

ويكي الغرفة الأمامية؟

</details>

---

> This is a blockquote, created by putting "> " at the start of each line.
> More text
>
> ---
>
> That's a horizontal rule
>
> > Nested blockquotes
> >
> > > Nested2
> > >
> > > > Nested3

---

| This is a | table |
| --- | --- |
| I know | how to make these |
| fear me | |

---

[[div class="styled-quote"]]

[[/div]]

---

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

---

[[div class="dark-styled-quote"]]

[[/div]]

---

[[div class="darkblock"]]

[[/div]]

---

The title and header font is Zilla Slab.
The body font is Bodo Moni
The monospaced font is Bodoni Modo

---

Big, Big, Chungus, Big Chungus, Big Chungus.
**Big, Big, Chungus, Big Chungus, Big Chungus.**
*Big, Big, Chungus, Big Chungus, Big Chungus.*
Big, Big, Chungus, Big Chungus, Big Chungus.
Big, Big, Chungus, Big Chungus, Big Chungus.
Big, Big, Chungus, Big Chungus, Big Chungus.

---

<details>
<summary>+ Theme Code</summary>

```
@import url(https://backrooms-wiki.wdfiles.com/local--code/component%3Apatch/1);

@import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@300&display=swap');

.main-font {
    font-family: 'Bodoni Moda', serif;
}

.customFont {
    font-family: 'Roboto mono', serif;
}

:root {
   --theme-base: "black-highlighter";
   --theme-id: "liminal";
   --theme-name: "Liminal Theme";

   --logo-image: url("    http://backrooms-wiki.wikidot.com/local--files/theme:decay/Decay%20logo");
   --header-title: "Decay";
   --header-subtitle: "Our days are numbered";

   --body-font: 'Bodoni Moda', serif;
   --header-font: 'Bodoni Moda', serif;
   --title-font: 'Bodoni Moda', serif;
   --mono-font: ''Bodoni Moda', serif;

   --white-monochrome: 233, 233, 226;
   --pale-gray-monochrome: 176, 176, 176;
   --light-gray-monochrome: 145, 121, 0;
   --gray-monochrome: 45, 45, 52;
   --black-monochrome: 0, 0, 0;
   --bright-accent: 116, 116, 113;
   --medium-accent: 22, 22, 29;
   --dark-accent: 22, 22, 29;
   --pale-accent: 22, 22, 29;
   --thing: 255, 255, 255;

   --swatch-topmenu-border-color: var(--medium-accent);

   --link-color: 0, 0, 0;
   --hover-link-color: 0, 0, 0;

   --background-gradient-distance: 0rem;

   --gradient-header: linear-gradient(to top,
      rgba(var(--medium-accent)) 0%,
      rgba(var(--medium-accent), 0.90) 100%
   );
   --diagonal-stripes: linear-gradient(transparent 0);
}

#skrollr-body {
   background-image:none
}

#container {
   background-image: none
}

div#page-options-bottom-2 > a, div#page-options-bottom > a {
   border-radius: 0em;
   -moz-border-radius: 0em;
   border: none;
}

div#page-options-bottom-2 > a:active, div#page-options-bottom-2 > a:hover, div#page-options-bottom > a:active, div#page-options-bottom > a:hover {
   border: none;
}

#header, #top-bar {
   background-attachment: scroll;
}

#header {
   background-image: none;
}

#page-title {
    border-color: rgb(var(--light-gray-monochrome));
    color: rgb(var(--dark-accent))!important;
    font-size: 3rem;
}

#header::before {
   content: "";
   position: absolute;
   height: 80%;
   width: 100%;
   left: 0;
   top: 0;
   background-image: var(--logo-image);
   background-size: auto 18rem;
   background-position: center;
   background-repeat: no-repeat;
   opacity: 0.7;
}

#header h1, #header h1 a {
   font-size: 4rem;
   position: absolute;
   top: 0.05rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
   z-index: 0;
}

#header h2, #header h2 span, #header h2 span::before {
   font-size: 1.5rem;
   position: absolute;
   top: 1.9rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
}

#header h1 a::before, #header h2 span::before {
   text-shadow: .063rem 0.1rem 0.1rem #0c0c0c;
   color: white;
   line-height: 0.7
}

h1 {
    font-size: 2.7rem;
    color:rgb(var(--dark-accent));
    line-height: 1
}

h2 {
    font-size: 2.4rem;
    color:rgb(var(--dark-accent));
    line-height: 1
}

h3 {
    font-size: 2.2rem;
    color:rgb(var(--dark-accent));
    line-height: 1
}

h4 {
    font-size: 2.0rem;
    color:rgb(var(--dark-accent));
    line-height: 1
}

h5 {
    font-size: 1.8rem;
    color:rgb(var(--dark-accent));
    line-height: 1
}

h6 {
    font-size: 1.6rem;
    color:rgb(var(--dark-accent));
    line-height: 1
}

a.newpage {
   background: transparent;
   text-decoration: none
}

a.newpage {
   color: rgb(var(--newpage-color))
}

blockquote {
   box-shadow: 0.2rem 0.4rem 1.2rem rgba(0,0,0,.25);
}

.styled-quote {
   background-color:rgb(var(--pale-gray-monochrome));
   border-left: 0.5rem solid rgba(var(--gray-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0.2rem 0.4rem 1.2rem rgba(0,0,0,.25);
}

.dark-styled-quote {
   background-color:rgb(var(--gray-monochrome));
   border-left: 0.5rem solid rgba(var(--pale-gray-monochrome));
   color:rgb(var(--white-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0.2rem 0.4rem 1.2rem rgba(0,0,0,.25);
}

.dark-styled-quote a{
color: rgb(var(--swatch-menubg-medium-color));
}

.lightblock {
   background-color:rgb(var(--white-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0 0.8rem 1.2rem rgba(0,0,0,.25);
}

.darkblock {
   background-color:rgb(var(--gray-monochrome));
   color:rgb(var(--white-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0 0.8rem 1.2rem rgba(0,0,0,.25);
}

.darkblock a {
color: rgb(var(--swatch-menubg-medium-color));
}
```

</details>

---

<details>
<summary>Author(s)</summary>

Written by [Sariastuff](https://www.wikidot.com/user:info/sariastuff)
[Author page](https://backrooms-wiki.wikidot.com/saria)

| Other Pages By This Author | |
| --- | --- |
| Levels | [[level-63|Tranquility]] | [[level-204|The Grand Jungle]] | [[level-480|Inconvenience Store]] |
| Sub-sections | N/A |
| Rooms | [[the-shrine|The Shrine]] |
| Entitles | [[entity-152|Xeroxes]] | [[entity-197|Jazzheads]] | [The Decay](https://backrooms-wiki.wikidot.com/the-decay) |
| Objects | [[object-26|Maiden's Ink]] | [[object-42|Bottled Lightning]] |
| GOIs | N/A |
| POIs | N/A |
| Canons | [[decay-canon-hub|Decay]] |
| Tales | [The Survivor](https://backrooms-wiki.wikidot.com/the-survivor) | [Seed of darkness](https://backrooms-wiki.wikidot.com/seed-of-darkness) | [Rendezvous](https://backrooms-wiki.wikidot.com/rendezvous) | [Something Strange, In The Neighbourhood](https://backrooms-wiki.wikidot.com/something-strange-in-the-neighbourhood) | [Informed opinion](https://backrooms-wiki.wikidot.com/informed-opinion) | [I do It For Them](https://backrooms-wiki.wikidot.com/i-do-it-for-them) | [[back-and-forth|Back and forth]] (Collab) | [Love in Liminality](https://backrooms-wiki.wikidot.com/love-in-liminality) |
| Themes | [[theme-decay|Decay (Theme)]] | [[theme-tra|Travelrooms Agency]] | [[theme-scrapyard|Scrapyard]] | [[theme-halloween2021|Halloween 2021]] |

</details>

### Footnotes

[^1]: 1 . 'foot' note hehe

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:decay)
