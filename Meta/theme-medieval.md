---
title: "Medieval Theme"
slug: "theme:medieval"
source_url: "https://backrooms-wiki.wikidot.com/theme:medieval"
type: "Meta"
wiki_tags: ["paper-theme", "theme"]
rating: 18
revision: 27
updated: "02 Nov 2026 15:29"
word_count: 2388
image: "media/_external/cdn6.picryl.com/11df7baafe-die-rabe-8e12eb-640.jpg"
aliases: ["Medieval Theme", "theme:medieval"]
---

# Medieval Theme

> [!abstract] Medieval Theme
> **Type:** Meta · **Rating:** +18
> Updated 02 Nov 2026 · rev 27 · 11 min read
> **Tags:** `paper-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:medieval)

![[media/_external/cdn6.picryl.com/11df7baafe-die-rabe-8e12eb-640.jpg|A drawing of a castle on the top of a hill.]]

*Untold deeds await the brave.*

This theme was created by [XRaggiX](https://www.wikidot.com/user:info/xraggix).

There isn't any specific connection to a group or canon, feel free to use the theme as you wish.

To import this theme to your page, put the following text anywhere inside it:

[[include :backrooms-wiki:theme:medieval]]

## Examples

A horizontal rule can be created with 5 hyphens "-----" and extends across the whole page if it's not placed inside anything (eg a blockquote). The lines separating sections of this document are horizontal rules.

---

Titles can be created by putting between one and six plus "+" at the start of the line

<details>
<summary>+ Titles</summary>

## First Title

### Second Title

#### Third Title

##### Fourth Title

###### Fifth Title

###### Sixth Title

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

To make a dropcap latter span class, type:

```
[[span class="dropcap"]]your_letter[[/span]]
```

Also coming in a white variant:

```
[[span class="dropcap-white"]]your_letter[[/span]]
```

[[div class="paperblock"]]

[[/div]]

[[div class="paperblock2"]]

[[/div]]

[[div class="paperblock3"]]

[[/div]]

[[div class="paperblock4"]]

[[/div]]

[[div class="darkblock"]]

[[/div]]

[[div class="styled-quote"]]

[[/div]]

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

[[div class="light-styled-quote"]]

[[/div]]

[[div class="borderblock"]]

[[/div]]

[[div class="bannerblock"]]

[[/div]]

[[div class="bannerblock3"]]

[[/div]]

To obtain a double banner, type:

```
[[div class="containerbanner"]]
    [[div class="bannerblock2"]]

    [[/div]]

    [[div class="bannerblock2"]]

    [[/div]]

[[/div]]
```

[[div class="bannerblock2"]]

[[/div]]

[[div class="bannerblock2"]]

[[/div]]

Normal text.
**Bolded text.**
*Italicized text.*
Underlined text.
Cut text.
Mono text.
superscript
subscript
[[level-0|Alive Link]]
[Dead Link](https://backrooms-wiki.wikidot.com/dead-link)

Fonts in this article are Almendra, UnifrakturMaguntia, and Goudy_Initialenregular.

<details>
<summary>+ Theme Code</summary>

```
@import url('https://fonts.googleapis.com/css2?family=UnifrakturMaguntia&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Almendra&display=swap');
@import url('https://backrooms-wiki.wikidot.com/local--files/theme:medieval/stylesheet.css');

@import url(https://backrooms-wiki.wdfiles.com/local--code/component%3Apatch/1);

:root {
   --theme-base: "black-highlighter";
   --theme-id: "Medieval";
   --theme-name: "Medieval Theme";
   --header-height-on-mobile: 17rem;
   --header-height-on-desktop: 17rem;

   --logo-image: url("https://backrooms-wiki.wikidot.com/local--files/theme:medieval/viv-versiom.png");
   --header-title: "The Backrooms";
   --header-subtitle: "Thy steps were known before thee.";

   --body-font: 'Almendra', serif;
   --header-font: 'UnifrakturMaguntia', serif;
   --title-font: 'Almendra', serif;
   --mono-font: 'Almendra', serif;

   --white-monochrome: 232, 220, 195;
   --pale-gray-monochrome: 220, 207, 180;
   --light-gray-monochrome: 115, 41, 28;
   --gray-monochrome: 107, 33, 26;
   --black-monochrome: 43, 36, 30;
   --bright-accent: 217, 160, 91;
   --medium-accent: 140, 97, 49;
   --dark-accent: 43, 31, 25;
   --pale-accent: 245, 237, 218;

   --swatch-topmenu-border-color: var(--medium-accent);
   --swatch-topmenu-bg-color: var(--gray-monochrome);

   --link-color: 122, 8, 8;
   --hover-link-color: 65, 0, 0;
   --newpage-color: 215, 60, 45;
   --visited-link-color: 95, 25, 10;

   --background-gradient-distance: 0rem;

   --gradient-header: linear-gradient(to top,
      rgba(var(--medium-accent)) 0%,
      rgba(var(--medium-accent), 0.90) 100%
   );
   --diagonal-stripes: linear-gradient(transparent 0);
   --tabs-bottom-border-color: var(--swatch-primary-darker);
}

#skrollr-body {
   background-image:radial-gradient(circle, rgb(var(--medium-accent)) 50%, transparent 0);
   background-repeat: repeat;
   background-size: 0.25em 0.25em;
   width: 100%;
   height: 7.5rem;
}

#side-bar {
    background-image: url(https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/2917f000-16b5-41a4-a142-3c9cc142d176/d4d80w4-684a7059-72cb-42e1-b1ce-e8ecf3108645.jpg/v1/fill/w_900,h_630,q_75,strp/parchment_landscape_i_by_steamrider86_d4d80w4-fullview.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NjMwIiwicGF0aCI6Ii9mLzI5MTdmMDAwLTE2YjUtNDFhNC1hMTQyLTNjOWNjMTQyZDE3Ni9kNGQ4MHc0LTY4NGE3MDU5LTcyY2ItNDJlMS1iMWNlLWU4ZWNmMzEwODY0NS5qcGciLCJ3aWR0aCI6Ijw9OTAwIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmltYWdlLm9wZXJhdGlvbnMiXX0.J6feL4_EtWTcqAa5-qg8U_k5rcaYWSiwM6_Ot4vsjD0);
    background-position: center;
    background-repeat: repeat;
    border-right: 6px double #8a6f27;
    border-top: 6px double #8a6f27;
}

#container {
    background-color: #000000;
    background-image: url("https://backrooms-wiki.wikidot.com/local--files/theme:medieval/ravenna.png");
    background-size: 35%;
    background-repeat: repeat;
}

#main-content{
    background: url(https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/2917f000-16b5-41a4-a142-3c9cc142d176/d4d80w4-684a7059-72cb-42e1-b1ce-e8ecf3108645.jpg/v1/fill/w_900,h_630,q_75,strp/parchment_landscape_i_by_steamrider86_d4d80w4-fullview.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NjMwIiwicGF0aCI6Ii9mLzI5MTdmMDAwLTE2YjUtNDFhNC1hMTQyLTNjOWNjMTQyZDE3Ni9kNGQ4MHc0LTY4NGE3MDU5LTcyY2ItNDJlMS1iMWNlLWU4ZWNmMzEwODY0NS5qcGciLCJ3aWR0aCI6Ijw9OTAwIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmltYWdlLm9wZXJhdGlvbnMiXX0.J6feL4_EtWTcqAa5-qg8U_k5rcaYWSiwM6_Ot4vsjD0);
    color: black;
    border: #3d2319 double 5px;
    box-shadow: 5px 8px 24px rgba(0, 0, 0, 0.65);
    font-size: 17px;
    margin-top: 2em;
    margin-bottom: 5em;
    padding: 1.3em;
    --title-font: 'UnifrakturMaguntia', serif;
}

#main-content::after {
    left: calc(1rem + 12px);
    background-position: center left calc(1rem + 12px);
}

div#page-options-bottom-2 > a, div#page-options-bottom > a {
   border-radius: 0em;
   -moz-border-radius: 0em;
   border: none;
}

div#page-options-bottom-2 > a:active, div#page-options-bottom-2 > a:hover, div#page-options-bottom > a:active, div#page-options-bottom > a:hover {
   border: none;
}

#header {
    background-color: transparent;
    background-image: radial-gradient(ellipse 58% 60% at center center,rgba(217, 160, 91, 0.85) 0%, rgba(217, 160, 91, 0.40) 25%, rgba(217, 160, 91, 0.15) 60%, rgba(0, 0, 0, 0) 100%);
    background-position: center -40%;
    background-repeat: no-repeat;
}

#header::before {
   content: "";
   position: absolute;
   height: 100%;
   width: 100%;
   left: 1%;
   top: -23%;
   background-image: var(--logo-image);
   background-size: auto 20rem;
   background-position: centre;
   background-repeat: no-repeat;
   opacity: 0.5;
}

#header h1, #header h1 a {
   position: absolute;
   top: 1rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
   z-index: 0;
}

#header h2, #header h2 span, #header h2 span::before {
   position: absolute;
   top: 1.8rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
   font-size: 1.2rem;
   font-family: 'Almendra', serif;
}

#header h1 a::before, #header h2 span::before {
   text-shadow: 0.2rem 0.2rem 0.15rem #0c0c0c;
}

a.newpage {
   background: transparent;
   text-decoration: none;
   color: rgb(var(--newpage-color));
}

.dropcap, .dropcap-white {
    font-family: 'Goudy_Initialenregular', serif;
    font-size: 3rem;
}

.dropcap-white {
    color:rgb(var(--white-monochrome));
}

.scp-image-block, .image-block {
    background: url(https://www.publicdomainpictures.net/pictures/150000/nahled/holz-textur-14521690628cE.jpg);
    padding: 24px;
    box-sizing: border-box;
    box-shadow: 0 18px 40px rgba(0,0,0,0.55), inset 0 0 0 6px #5c3a21;
    border-radius: 2px;
    margin: 1.5rem auto;
}

:is(div.image-block,div.scp-image-block) :is(.image-caption,.scp-image-caption) {
    background-color: #dfb237;
    border: none;
    color: #1a1a1a;
    margin-top: 12px;
    padding: 0;
}

blockquote {
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.styled-quote {
   background-color:rgb(var(--pale-gray-monochrome));
   border-left: 0.5rem solid rgba(var(--gray-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.dark-styled-quote {
   background-color:rgb(var(--gray-monochrome));
   border-left: 0.5rem solid rgba(var(--pale-gray-monochrome));
   color:rgb(var(--white-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.lightblock {
   background-color:rgb(var(--white-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.light-styled-quote {
   background-color:rgb(var(--white-monochrome));
   border-left: 0.5rem solid rgba(var(--gray-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.darkblock {
   background-color:rgb(var(--gray-monochrome));
   color:rgb(var(--white-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.borderblock {
    background-color: rgb(var(--pale-gray-monochrome));
    color: rgb(var(--dark-green-darker));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    border: solid 0.3rem rgb(var(--gray-monochrome));
    letter-spacing: 0px;
    box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
    border-radius: 3px;
}

.paperblock {
    width: auto;
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    background: url(https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/2917f000-16b5-41a4-a142-3c9cc142d176/d4rlqyy-47cda9ee-f7cf-4dab-b4a9-e4eedcfa2ca1.jpg/v1/fit/w_828,h_1226,q_70,strp/parchment_paper_5_by_steamrider86_d4rlqyy-414w-2x.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9MTMzMiIsInBhdGgiOiIvZi8yOTE3ZjAwMC0xNmI1LTQxYTQtYTE0Mi0zYzljYzE0MmQxNzYvZDRybHF5eS00N2NkYTllZS1mN2NmLTRkYWItYjRhOS1lNGVlZGNmYTJjYTEuanBnIiwid2lkdGgiOiI8PTkwMCJ9XV0sImF1ZCI6WyJ1cm46c2VydmljZTppbWFnZS5vcGVyYXRpb25zIl19.iVObl6SvcKEzznp5BdHxulky4oSCrwCW0PiWfUZujUY) repeat center;
    text-shadow: 1px 1px 1px rgba(0,0,0,.25);
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.paperblock2 {
    width: auto;
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    background: url(https://backrooms-wiki.wikidot.com/local--files/theme:medieval/altes-papier-pergament-hintergrund-1661429050u02.jpg);
    text-shadow: 1px 1px 1px rgba(0,0,0,.25);
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
    color: rgb(var(--white-monochrome));
}

.paperblock3 {
    width: auto;
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    background:url(https://www.publicdomainpictures.net/pictures/210000/velka/green-paper.jpg);
    text-shadow: 1px 1px 1px rgba(0,0,0,.25);
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
    color: black;
}

.paperblock4 {
    width: auto;
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem; background:url(https://images.rawpixel.com/image_800/cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDIyLTA1L3B4NjUwODQ3LWltYWdlLWpvYjYzMC1hXzIuanBn.jpg);
    text-shadow: 1px 1px 1px rgba(0,0,0,.25);
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.bannerblock {
    background: url(https://backrooms-wiki.wikidot.com/local--files/theme:medieval/background_by_gixor_da86id.jpg);

    border-top:  13px solid #e6a840;
    border-left: 5px solid #e6a840;
    border-right: 5px solid #e6a840;

    padding: 2em 2em 6.5em 2em;
    color: #f5e7da;
    margin: 0 auto 2em auto;
    width: 45%;

    max-width: 400px;
    clip-path: polygon(0% 0%, 100% 0%, 100% 70%, 50% 100%, 0% 70%);
    filter: drop-shadow(5px 10px 8px rgba(0, 0, 0, 0.5));
    text-align: center;
    box-sizing: border-box;
}

.bannerblock2 {
    background: url(https://backrooms-wiki.wikidot.com/local--files/theme:medieval/green-material-background.jpg);

    border-top:  13px solid #e6a840;
    border-left: 5px solid #e6a840;
    border-right: 5px solid #e6a840;

    padding: 2em 2em 6.5em 2em;
    color: #f5e7da;
    margin: 0;
    width: 42%;

    max-width: 400px;
    clip-path: polygon(0% 0%, 100% 0%, 100% 70%, 50% 100%, 0% 70%);
    filter: drop-shadow(5px 10px 8px rgba(0, 0, 0, 0.5));
    text-align: center;
    box-sizing: border-box;
}

.bannerblock3 {
    background: url(https://backrooms-wiki.wikidot.com/local--files/theme:medieval/background_by_gixor_da86id.jpg);

    border-top: 13px solid #e6a840;
    border-left: 5px solid #e6a840;
    border-right: 5px solid #e6a840;

    padding: 2em 2em 7.5em 2em;
    color: #f5e7da;
    margin: 0 auto 2em auto;
    width: 45%;

    max-width: 400px;
    text-align: center;
    box-sizing: border-box;
    clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 50% 79%, 0% 100%);
}

.bannerblock, .bannerblock2, .bannerblock3{
    --link-color: 255, 235, 180;
    --hover-link-color: 245, 215, 130;
    --visited-link-color: 210, 180, 110;
    --newpage-color: 255, 140, 120;
}

.darkblock, .dark-styled-quote, .paperblock2 {
    --link-color: 255, 235, 180;
    --hover-link-color: 245, 215, 130;
    --visited-link-color: 210, 180, 110;
    --newpage-color: 255, 175, 195;
}

.containerbanner {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    width: 100%;
    margin-bottom: 2em;
    box-sizing: border-box;
}

@media screen and (max-width: 56.25rem) {
    .bannerblock,
    .bannerblock2,
    .bannerblock3 {
        width: 100%;
        max-width: none;
    }
}
```

</details>

---

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[theme-medieval|Medieval Theme]]" by XRaggiX, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[theme-medieval|https://backrooms-wiki.wikidot.com/theme:medieval]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/theme:medieval">Medieval Theme</a>" by XRaggiX, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/theme:medieval">https://backrooms-wiki.wikidot.com/theme:medieval</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

> **Name:** Die Rabe. - A Drawing of a castle on top of a Hill
> **Author:** New York Public Library
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://picryl.com/media/die-rabe-8e12eb](https://picryl.com/media/die-rabe-8e12eb)

> **Name:** ravenna.png
> **Author:** Sentel
> **License:** [CC-BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.it)
> **Source Link:** [https://github.com/atlemo/SubtlePatterns](https://github.com/atlemo/SubtlePatterns)

> **Name:** Old Paper Parchment Background
> **Author:** Martina Stokow
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.publicdomainpictures.net/en/view-image.php?image=462939&picture=old-paper-parchment-background](https://www.publicdomainpictures.net/en/view-image.php?image=462939&picture=old-paper-parchment-background)

> **Name:** Parchment Paper 5
> **Author:** Steamrider86
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.deviantart.com/steamrider86/art/Parchment-Paper-5-288229066](https://www.deviantart.com/steamrider86/art/Parchment-Paper-5-288229066)

> **Name:** Parchment Landscape I
> **Author:** Steamrider86
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.deviantart.com/steamrider86/art/Parchment-Landscape-I-264074116](https://www.deviantart.com/steamrider86/art/Parchment-Landscape-I-264074116)

> **Name:** Background
> **Author:** Gixor
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.deviantart.com/gixor/art/Background-17177845](https://www.deviantart.com/gixor/art/Background-17177845)

> **Name:** Green Material Background
> **Author:** Alex Borland
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.publicdomainpictures.net/en/view-image.php?image=234192&picture=green-material-background](https://www.publicdomainpictures.net/en/view-image.php?image=234192&picture=green-material-background)

> **Name:** Papel verde
> **Author:** Dawn Hudson
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.publicdomainpictures.net/es/view-image.php?image=204837&picture=papel-verde&__cf_chl_f_tk=Ie4.swSM1GtnJa.1Ey1SnyoWL3IKZNLhh7UaMMPrna4-1783021829-1.0.1.1-GZRpBu38hjNtS8xu7BvRTxNByJ4LH3secNMaB8m1r2k](https://www.publicdomainpictures.net/es/view-image.php?image=204837&picture=papel-verde&__cf_chl_f_tk=Ie4.swSM1GtnJa.1Ey1SnyoWL3IKZNLhh7UaMMPrna4-1783021829-1.0.1.1-GZRpBu38hjNtS8xu7BvRTxNByJ4LH3secNMaB8m1r2k)

> **Name:** Wood Texture
> **Author:** kai Stachowiak
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.publicdomainpictures.net/en/view-image.php?image=143853&picture=wood-texture](https://www.publicdomainpictures.net/en/view-image.php?image=143853&picture=wood-texture)

> **Name:** viv-versiom.png
> **Author:** Firkin
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://openclipart.org/detail/231730/banner-2](https://openclipart.org/detail/231730/banner-2)
> **Additional Notes:** Edited to add a background coloring to it.

> **Name:** Old paper texture background
> **Author:** Teddy
> **License:** [Public domain](https://creativecommons.org/publicdomain/zero/1.0/)
> **Source Link:** [https://www.rawpixel.com/image/6130364/old-paper-texture-background-simple-design](https://www.rawpixel.com/image/6130364/old-paper-texture-background-simple-design)

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

<details>
<summary>Source & license</summary>

‡ Licensing / Citation ‡ Hide Licensing / Citation Cite this page as: " Medieval Theme " by XRaggiX, from the Backrooms Wiki . Source: https://backrooms-wiki.wikidot.com/theme:medieval . Licensed under CC BY-SA-3.0 . _ + Embed citation as HTML - Embed citation as HTML "<a href="https://backrooms-wiki.wikidot.com/theme:medieval">Medieval Theme</a>" by XRaggiX, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/theme:medieval">https://backrooms-wiki.wikidot.com/theme:medieval</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>. Name: Die Rabe. - A Drawing of a castle on top of a Hill Author: New York Public Library License: Public domain Source Link: https://picryl.com/media/die-rabe-8e12eb Name: ravenna.png Author: Sentel License: CC-BY-SA 3.0 Source Link: https://github.com/atlemo/SubtlePatterns Name: Old Paper Parchment Background Author: Martina Stokow License: Public domain Source Link: https://www.publicdomainpictures.net/en/view-image.php?image=462939&picture=old-paper-parchment-background Name: Parchment Paper 5 Author: Steamrider86 License: Public domain Source Link: https://www.deviantart.com/steamrider86/art/Parchment-Paper-5-288229066 Name: Parchment Landscape I Author: Steamrider86 License: Public domain Source Link: https://www.deviantart.com/steamrider86/art/Parchment-Landscape-I-264074116 Name: Background Author: Gixor License: Public domain Source Link: https://www.deviantart.com/gixor/art/Background-17177845 Name: Green Material Background Author: Alex Borland License: Public domain Source Link: https://www.publicdomainpictures.net/en/view-image.php?image=234192&picture=green-material-background Name: Papel verde Author: Dawn Hudson License: Public domain Source Link: https://www.publicdomainpictures.net/es/view-image.php?image=204837&picture=papel-verde&__cf_chl_f_tk=Ie4.swSM1GtnJa.1Ey1SnyoWL3IKZNLhh7UaMMPrna4-1783021829-1.0.1.1-GZRpBu38hjNtS8xu7BvRTxNByJ4LH3secNMaB8m1r2k Name: Wood Texture Author: kai Stachowiak License: Public domain Source Link: https://www.publicdomainpictures.net/en/view-image.php?image=143853&picture=wood-texture Name: viv-versiom.png Author: Firkin License: Public domain Source Link: https://openclipart.org/detail/231730/banner-2 Additional Notes: Edited to add a background coloring to it. Name: Old paper texture background Author: Teddy License: Public domain Source Link: https://www.rawpixel.com/im

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:medieval)
