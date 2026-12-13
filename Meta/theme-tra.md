---
title: "Travel Rooms Agency"
slug: "theme:tra"
source_url: "https://backrooms-wiki.wikidot.com/theme:tra"
type: "Meta"
wiki_tags: ["_legacy_theme", "goi-theme", "theme"]
rating: 20
revision: 64
updated: "14 Oct 2023 17:46"
word_count: 1397
image: "media/tra-theme/TRAAAAAHHHHHH THE PAIN.png"
aliases: ["Travel Rooms Agency", "theme:tra"]
---

# Travel Rooms Agency

> [!abstract] Travel Rooms Agency
> **Type:** Meta · **Rating:** +20
> Updated 14 Oct 2023 · rev 64 · 6 min read
> **Tags:** `goi-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:tra)

Aloha, Wanderers! Should you wish to mark your works with our special TRA theme™, all you have to do is include this text below!

[[include :backrooms-wiki:Theme:TRA]]

## The benefits of equipping yourself with TRA theme™

![[media/tra-theme/TRAAAAAHHHHHH%20THE%20PAIN.png]]

*Come check out the nice, soothing isolation of Level 0!*

You can create a horizontal rule with 5, yes, you heard me right, *just* 5 hyphens "-----"! Not enough? Well, it extends across the whole page if it's not placed inside anything (ex: a blockquote)! That oughtta seal the deal, right? Here's a demonstration of the power of these hyphen lines!

---

TRA theme™ also ensures that titles can be created by putting between one and six "+" at the start of the line, like so!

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

This is a tab view. Check out our sleek and elegant designs!

</details>
<details>
<summary>TabTwo</summary>

A demonstration of our MultiView™ technology at it's finest!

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

See how greatly our tech can handle this text? But wait, *it gets better!*

</details>
<details>
<summary>All this text here is made for demonstrational and informational purposes. Do not try this at home!</summary>

Check out our long tab names!

</details>
<details>
<summary>Example Tab</summary>

> [!quote] Excerpt
> Ever wanted to get away from the darkness?

Ever wanted to be enveloped in it?

</details>
<details>
<summary>Another Tab</summary>

> One block!
>
> > Two blocks!
> >
> > > Three blocks!
> > >
> > > > Four blocks! And you can have all that for a reduced price of 449.99 euros!

</details>
<details>
<summary>And Another Tab</summary>

> Check this out!
> Here's more of our tech!

</details>
<details>
<summary>One More Tab</summary>

So much light!

But so much darkness as well…

</details>

---

> This is our latest design of the blockquote, created by putting "> " at the start of each line.
> Some more words from us!
>
> ---
>
> A horizontal rule, as demonstrated earlier!
>
> > Some blockquotes inside eachother…
> >
> > > Voila! Even more!
> > >
> > > > And it doesn't stop there!

---

| This is a | table |
| --- | --- |
| Check out | Our sleek |
| And comfortable design | |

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

The title and header font is Righteous.
The body font is Red Hat Display
The monospaced font is also Red Hat Display!

---

Somewhere, over the rainbow…
**Way, up high…**
*And, the, dreams that you dream of*
Once in a lullaby, oh!
Somewhere, over the rainbow
Blue, birds fly…

---

<details>
<summary>+ Theme Code</summary>

```
@import url(https://backrooms-wiki.wdfiles.com/local--code/component%3Apatch/1);

@import url('https://fonts.googleapis.com/css2?family=Red+Hat+Display&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Righteous&display=swap');
.main-font {
    font-family: 'Righteous', cursive;
}

.customFont {
    font-family: font-family: 'Red Hat Display', sans-serif;
}

:root {
   --theme-base: "black-highlighter";
   --theme-id: "liminal";
   --theme-name: "Liminal Theme";

   --logo-image: url("http://backrooms-wiki.wdfiles.com/local--files/spoofyboofy-s-loft/backroom_logo_transparent_final.png");
   --header-title: "Travel Rooms Agency";
   --header-subtitle: "Wish you were here!";

   --body-font: 'Red Hat Display', sans-serif;
   --header-font: 'Righteous', cursive;
   --title-font: 'Righteous', cursive;
   --mono-font: 'Red Hat Display', sans-serif;

   --white-monochrome: 234, 212, 255;
   --pale-gray-monochrome: 204, 142, 222;
   --light-gray-monochrome: 139, 120, 207;
   --gray-monochrome: 80, 25, 97;
   --black-monochrome: 121, 59, 148;
   --bright-accent: 196, 69, 190;
   --medium-accent: 110, 36, 133;
   --dark-accent: 80, 25, 97;
   --pale-accent: 127, 51, 150;
   --swatch-menubg-dark-color: var(--pale-accent);
   --thing: 255, 255, 255;

   --swatch-topmenu-border-color: var(--medium-accent);

   --link-color: 113, 48, 242;
   --hover-link-color: 69, 2, 201;

   --background-gradient-distance: 0rem;

   --gradient-header: linear-gradient(to top,
      rgba(var(--medium-accent)) 50%,
      rgba(var(--medium-accent), 0.90) 50%
   );
   --diagonal-stripes: linear-gradient(transparent 0);
}

#skrollr-body {
    width: 100%;
    position: absolute;
    top: 0;
    left: 0;
    background-image: url("http://backrooms-sandbox-2.wikidot.com/local--files/tra-theme/final%20banner%20upload%20god%20please");
    background-repeat: repeat-x;
    background-size:  cover;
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
   left: -18.5rem;
   top: 0;
   background-image: var(--logo-image);
   background-size: contain;
   background-position: center;
   background-repeat: no-repeat;
   opacity: 1;
}

#header h1, #header h1 a {
   font-size: 3rem;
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

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:tra)
