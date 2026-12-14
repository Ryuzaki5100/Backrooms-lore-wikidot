---
title: "Dreams"
slug: "theme:dreams"
source_url: "https://backrooms-wiki.wikidot.com/theme:dreams"
type: "Meta"
wiki_tags: ["monochrome-theme", "theme"]
rating: 21
revision: 49
updated: "25 Dec 2024 06:55"
word_count: 3447
image: "media/level-0/cc_lvl0.jpg"
aliases: ["Dreams", "theme:dreams"]
---

# Dreams

> [!abstract] Dreams
> **Type:** Meta · **Rating:** +21
> Updated 25 Dec 2024 · rev 49 · 16 min read
> **Tags:** `monochrome-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:dreams)

This theme was based on [RU Backrooms Wiki](http://ru-backrooms-wiki.wikidot.com) site theme and created by [mynameismx](https://www.wikidot.com/user:info/mynameismx).

To import it into your pages, use:

> [[include :backrooms-wiki:theme:dreams]]

## Theme settings

Add theme settings to your [[include]] module to modify aspects of this theme.

> [[include :backrooms-wiki:theme:dreams setting|another setting]]

#### All theme settings:

**invert-colors=a** — Reverses theme colors.
**no-borders=a** — Removes borders from the main-content div block.
**old-subtitle=a** — Returns the old subtitle in the header ("A Dream in Reality").

## Examples

![[media/level-0/cc_lvl0.jpg]]

*This is the Image Block component.*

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

---

<details>
<summary>Tabulator</summary>

This is a tab view.

</details>
<details>
<summary>Tabulation</summary>

More text, HELL YEAH!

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
| You don't know | how to make these |
| right? | |

---

Foot[^1]
Text
Another text
*Text X3*
**Text X4**
TextTextTextTextText
Mono text
Text
Textmini txt
[[level-0|Working link]]
[Not working link](https://backrooms-wiki.wikidot.com/not-working-link)

---

[[div class="darkblock"]]

[[/div]]

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

[[div class="transparentblock"]]

[[/div]]

[[div class="dark-styled-quote"]]

[[/div]]

[[div class="light-styled-quote"]]

[[/div]]

### Title[^2]

---

<details>
<summary>+ Theme Code</summary>

```
@import url('https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Raleway&display=swap');

:root {
   --theme-base: "black-highlighter";
   --theme-id: "liminal";
   --theme-name: "Liminal Theme";

   --logo-image: url("");
   --header-title: "Backrooms";
   --header-subtitle: "A Dream Come True?";

   --body-font: 'Inter Tight', sans-serif;
   --header-font: 'Raleway', sans-serif;
   --title-font: 'Raleway', sans-serif;
   --mono-font: 'Fantasque Sans Mono', monospace;

   --black: 0, 0, 0;
   --white: 245, 245, 245;
   --a: 148, 131, 77;
   --8: 130, 130, 130;
   --0: 3, 252, 53;
   --m: 130, 176, 179;
   --x: 98, 119, 120;

   --swatch-topmenu-border-color: var(--white);

   --white-monochrome: var(--black);
   --pale-gray-monochrome: var(--8);
   --gray-monochrome: var(--8);
   --medium-accent: var(--8);
   --dark-accent: var(--black);
   --pale-accent: var(--8);
   --light-gray-monochrome: var(--8);
   --black-monochrome: var(--white);
   --bright-accent: var(--white);

   --background-gradient-distance: 0rem;

   --gradient-header: linear-gradient(to top,
      rgb(var(--white)),
      rgba(var(--white), 0.20)
   );

   --diagonal-stripes: linear-javascript:;gradient(transparent 0);

    --swatch-background: var(--black);
    --swatch-primary: var(--white);
    --swatch-primary-darker: var(--8);
    --swatch-primary-darkest: var(--white);

    --barColour: var(--8);
    --linkColour: var(--8);

    --swatch-menubg-color: var(--black);
    --swatch-menubg-light-color: var(--black);
    --swatch-menubg-medium-color: var(--white);
    --swatch-menubg-medium-dark-color: var(--white);
    --swatch-menubg-dark-color: var(--8);
    --swatch-menubg-black-color: var(--white);
    --swatch-menubg-hover-color: var(--8);
    --swatch-menutxt-dark-color: var(--white);
    --swatch-menutxt-light-color: var(--black);
    --swatch-border-color: var(--white);

    --link-color: var(--m);
    --visited-link-color: var(--x);
    --hover-link-color: var(--white);
    --newpage-color: var(--a);
    --sidebar-links-text: var(--white);
    --link-color-bright: var(--darkgray);
}

div#page-options-bottom-2 > a, div#page-options-bottom > a {
   border-radius: 0em;
   -moz-border-radius: 0em;
   border: none;
   transition: ease-in-out 0.2s,text-decoration-color 0s;
   padding: 3px;
}

div#page-options-bottom-2 > a:active, div#page-options-bottom-2 > a:hover, div#page-options-bottom > a:active, div#page-options-bottom > a:hover {
   border: none;
   padding: 3px;
   transform: translateY(-2px);
}

#main-content a:not(span.printuser a, .page-rate-widget-box a, div#page-options-bottom-2 > a, div#page-options-bottom > a, form#edit-page-form a) {
   transition: ease-in-out 0.2s,text-decoration-color 0s;
   padding:1px 3px;
}

#main-content a:not(span.printuser a, .page-rate-widget-box a, div#page-options-bottom-2 > a:active, div#page-options-bottom-2 > a:hover, div#page-options-bottom > a:active, div#page-options-bottom > a:hover, form#edit-page-form a:hover):hover {
   text-decoration: none;
   padding: 1px 3px;
   background: rgb(var(--white));
   color: rgb(var(--black));
}

@media only screen and (min-width: 769px) {
#main-content {
    padding: 2rem 3rem;
    -webkit-box-shadow: 0px 0px 60px 1px rgba(var(--white), 0.1), 0 0 40px rgba(var(--white), 0.1) inset;
    -moz-box-shadow: 0px 0px 60px 1px rgba(var(--white), 0.1), 0 0 40px rgba(var(--white), 0.1) inset;
    box-shadow: 0px 0px 60px 1px rgba(var(--white), 0.1), 0 0 40px rgba(var(--white), 0.1) inset;
    border-left: 1px solid rgba(var(--white),0.2);
    border-right: 1px solid rgba(var(--white),0.2);
}
}

#skrollr-body {
   background-image:none;
}

#side-bar .side-block.img-links div a img {
   filter: brightness(0) invert(1);
}

#side-bar .side-block div a img {
   transition: 0.2s;
   filter: none;
   filter: brightness(0) invert(1);
}

#side-bar .side-block div a:hover img {
    transform: scale(1.1);
}

#container {
   background-image: none;
}

#header, #top-bar {
   background-attachment: scroll;
}

#header {
   background-image: none;
}

#header::before {
   content: "";
   position: absolute;
   height: 100%;
   width: 100%;
   left: 0;
   top: -10px;
   background-image: var(--logo-image);
   background-size: auto 7rem;
   background-position: left;
   background-repeat: no-repeat;
   opacity: 0.7;
}

#header h1, #header h1 a {
   position: absolute;
   top: 1rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
   z-index: 0;
   transition: all .2s;
}

#header h1, #header h1 a:hover {
   transform: translateY(-2px);
   letter-spacing: 0.5px;
}

#header h2, #header h2 span, #header h2 span::before {
   position: absolute;
   top: 2rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
}

#header h1 a::before, #header h2 span::before {
   text-shadow: none;
}

blockquote {
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

.light-styled-quote {
   background-color:rgb(var(--white));
   border-left: 0.5rem solid rgba(var(--black));
   color:rgb(var(--black));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--black), 0.1) inset;
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--black), 0.1) inset;
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--black), 0.1) inset;
}

.dark-styled-quote {
   background-color:rgb(var(--black));
   color:rgb(var(--white));
   outline: 1px solid rgba(var(--white),0.2);
   border-left: calc(0.5rem - 1px) solid rgba(var(--white));
   padding: 0.1rem 1rem;
   margin: calc(0.5rem + 1px) 1px calc(0.5rem + 1px) 1px;
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

.lightblock {
   background-color:rgb(var(--white));
   color:rgb(var(--black));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--black), 0.1) inset;
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--black), 0.1) inset;
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--black), 0.1) inset;
}

.darkblock {
   background-color:rgb(var(--black));
   color:rgb(var(--white));
   outline: 1px solid rgba(var(--white),0.2);
   padding: 0.01rem 1rem;
   margin: calc(0.5rem + 1px) 1px calc(0.5rem + 1px) 1px;
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

.transparentblock {
   background-color: rgba(var(--white), 0.1);
   color:rgb(var(--white));
   border: 1px solid rgb(var(--white));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

.titleblock {
    background-color: rgba(var(--white), 0.1);
    color: rgb(var(--white));
    border: 1px solid rgb(var(--white));
    padding: 0.3rem 0.7rem;
    margin: 0.5rem 0 0.5rem 0;
    -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    width: max-content;
}

.titleblock h2, .titleblock h3, .titleblock h4, .titleblock h5, .titleblock h6 {
    margin: 0;
}

.light-styled-quote a, .dark-styled-quote a, .lightblock a, .darkblock a, .transparentblock a, titleblock a { color: rgb(var(--8)); }

.w-stars-rate-module {
    -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2);
    -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2);
    box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2);
}

.w-stars-rate-module .w-stars-rate-rating {
    background: rgb(var(--black)) !important;
}

.w-stars-rate-module .w-stars-rate-control {
    background: rgb(var(--black)) !important;
}

.w-stars-rate-module .w-stars-rate-votes {
    background: rgb(var(--black)) !important;
    box-shadow: none;
}

.page-rate-widget-box {
   -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2);
   -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2);
   box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2);
   background: rgb(var(--black));
   padding: .1em;
}

.page-rate-widget-box a:hover {
transform: none;
background: none;
}

hr {
   background-color: rgb(var(--white));
}

.yui-navset .yui-nav,
.yui-navset .yui-navset-top .yui-nav {
    border-color: rgb(var(--black));
    -webkit-box-shadow: 0 -webkit-calc(0.0625rem * 5) 0 0 rgb(var(--white));
    box-shadow: 0 calc(0.0625rem * 5) 0 0 rgb(var(--white));
}

.yui-navset .yui-nav a,
.yui-navset .yui-navset-top .yui-nav a {
    background-color: rgb(var(--black));
    color: rgb(var(--white));
    transition: all .2s;
}

.yui-navset .yui-nav a:hover,
.yui-navset .yui-nav a:focus {
    background: rgb(var(--white));
    color: rgb(var(--black));
}

.yui-navset .yui-nav a:hover {
    -webkit-box-shadow: 0px 0px 0px 1px rgb(var(--white));
    -moz-box-shadow: 0px 0px 0px 1px rgb(var(--white));
    box-shadow: 0px 0px 0px 1px rgb(var(--white));
    transform: translateY(-5px);
}

.yui-navset .yui-nav li,
.yui-navset .yui-navset-top .yui-nav li {
    background: rgb(var(--black));
    -webkit-box-shadow: 0 0 0 0.0625rem rgb(var(--white));
    box-shadow: 0 0 0 0.0625rem rgb(var(--white));
}

.yui-navset .yui-nav .selected,
.yui-navset .yui-navset-top .yui-nav .selected,
.yui-navset .yui-nav .selected:hover,
.yui-navset .yui-navset-top .yui-nav .selected:hover {
    color: rgb(var(--white));
}

.yui-navset .yui-nav .selected a,
.yui-navset .yui-nav .selected a em {
    color: rgb(var(--black));
}

.yui-navset .yui-nav .selected a {
    color: rgb(252, 252, 252) !important;
}

.yui-navset .yui-content {
    background-color: rgba(var(--white), 0.1);
}

.yui-navset .yui-content,
.yui-navset .yui-navset-top .yui-content {
    border-color: rgb(var(--white));
    -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

.yui-navset-left .yui-content {
    border-left-color: rgb(var(--black));
}

.yui-navset .yui-nav .selected a,
.yui-navset .yui-nav .selected a:focus,
.yui-navset .yui-nav .selected a:hover {
        background-color: rgb(var(--white));
        color: #000000;
}

div.blockquote, blockquote {
    background-color: rgba(var(--white), 0.1);
    color: rgb(var(--white));
    border: 1px solid rgb(var(--white));
}

table.wiki-content-table {
        background-color: rgba(var(--white), 0.1);
        color: rgb(var(--white));
        border: 1px solid rgb(var(--white));
        -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
        -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
        box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

table.wiki-content-table th {
        background-color: rgb(var(--white));
        color: rgb(var(--black));
        border: 1px solid rgb(var(--white));
}

.page-tags::before {
    content: "Tags";
}

.footnotes-footer {
    background-color: rgba(var(--white), 0.1);
    color: rgb(var(--white));
    border: 1px solid rgb(var(--white));
    -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

a.footnote-footer {
    color: rgb(var(--8));
}

.footnote-footer>a:first-of-type {
    color: rgb(var(--8));
}

.code {
    background-color: rgba(var(--white), 0.1);
    color: rgb(var(--white));
    border: 1px solid rgb(var(--white));
    -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

.scp-image-block {
    -webkit-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    -moz-box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
    box-shadow: 0px 0px 5px 2px rgba(var(--white), 0.2), 0 0 40px rgba(var(--white), 0.1) inset;
}

@media only screen and (max-width: 768px) {
   #header h1, #header h1 a {
    top: 20px;
    font-size: 170%;
}
   #header h2, #header h2 span, #header h2 span::before {
    top: 35px;
    font-size: 115%;
}
}

#search-top-box-form input[type='submit'] {
    background-color: rgb(var(--white));
}

#search-top-box-form input[type='submit']:hover, #search-top-box-form input[type='submit']:focus {
    background-color: rgb(var(--black));
    color: rgb(var(--white));
}

#login-status {
    background-color: rgb(var(--white));
    color: rgb(var(--black));
}

span.printuser {
    color: rgb(var(--8));
    padding: 0px 5px;
}

span.printuser:hover {
    background-color: rgb(var(--white));
}

span.printuser:hover > a {
    color: rgb(var(--black));
}

#login-status div#account-options a:hover {
    color: rgb(var(--white));
}

.page-tags::before {
    background-color: rgb(var(--white));
    color: rgb(var(--black));
}

#main-content .page-tags span a:hover { background:rgb(var(--white));color:rgb(var(--black));text-decoration:none; }

#side-bar .side-block:first-child {
    justify-content: center;
}

#side-bar div.menu-item {
    border: none;
}

#side-bar .heading, #side-bar .heading, #side-bar .side-block>.collapsible-block:first-child .collapsible-block-folded, #side-bar .side-block>.collapsible-block .collapsible-block-unfolded-link {
    background: rgb(var(--white));
}

#side-bar .heading p, #side-bar .side-block>.collapsible-block .collapsible-block-link {
    text-shadow: none;
    transition: ease-in-out 0.2s,text-decoration-color 0s;
}

#side-bar .side-block>.collapsible-block a.collapsible-block-link:after {
    filter: none;
}

#side-bar .collapsible-block-link:hover {
    background: rgba(var(--black),0.6);
}

#side-bar div.menu-item .text, #side-bar div.menu-item a {
    transition: ease-in-out 0.2s,text-decoration-color 0s;
}

#side-bar div.menu-item a:before {
    display: none;
}

#side-bar div.menu-item a:hover {
    background-color: rgba(var(--swatch-border-color),0.3);
}

#side-bar div.menu-item>:not(.collapsible-block), #side-bar div.menu-item>:not(:nth-child(2)):not(.collapsible-block) {
    border-left: none;
}

.change-textarea-size a {
    color: rgb(var(--black));
}

#footer {
    color: rgba(var(--black), .7);
}

#license-area {
    --link-color: var(--8);
    --visited-link-color: var(--8);
    --hover-link-color: var(--8);
    background-color: rgb(var(--black));
    color: rgb(var(--white));
}
```

</details>

### Footnotes

[^1]: 1 . note
[^2]: 2 . [[div class="titleblock"]] ++ H2 Title is recommended [[/div]]

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:dreams)
