---
title: "Repository"
slug: "theme:repository"
source_url: "https://backrooms-wiki.wikidot.com/theme:repository"
type: "Meta"
wiki_tags: ["_legacy_theme", "goi-theme", "theme"]
rating: 33
revision: 19
updated: "14 Oct 2023 17:44"
word_count: 1380
image: "media/theme-repository/emblem.gif"
aliases: ["Repository", "theme:repository"]
---

# Repository

> [!abstract] Repository
> **Type:** Meta · **Rating:** +33
> Updated 14 Oct 2023 · rev 19 · 6 min read
> **Tags:** `goi-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:repository)

This theme was created by chrono72.

To import this theme to your page, put the following text anywhere inside it:

[[include :backrooms-wiki:theme:repository]]

---

![[media/theme-repository/emblem.gif]]

*PEACE THROUGH POWER*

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

---

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

[[div class="styled-quote"]]

[[/div]]

---

<details>
<summary>+ Licences</summary>

## Fonts Used

---

###### Share Tech Mono

###### DM Mono

###### Nova Mono

###### NMS Regular

## Images

---

All images in this article were made by *chrono72* does not match any existing user name.

</details>
<details>
<summary>+ Source Code</summary>

```
@import url(https://backrooms-wiki.wdfiles.com/local--code/component%3Apatch/1);

@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@500&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Nova+Mono&display=swap');
:root {
    --logo-image: url("http://backrooms-wiki.wdfiles.com/local--files/theme%3Arepository/nexus.svg");
    --header-title: "THE REPOSITORY";
    --header-subtitle: "SCIENTIA POTENTIA EST";
    --header-height-on-desktop: 11rem;
    --swatch-text-general: 245, 245, 245;
    --swatch-secondary-color: 0, 0, 0;
    --swatch-background: 0, 0, 0;
    --swatch-primary: 0, 125, 250;
    --swatch-primary-darker: 0, 50, 175;
    --swatch-menubg-dark-color: 0, 0, 0;
    --rating-module-text-color: 0, 125, 250;
    --rating-module-button-color: 0, 125, 250;
    --swatch-menubg-color: 0, 10, 20;
    --swatch-menubg-hover-color: 0, 125, 250;
    --swatch-primary-darkest: 0, 125, 250;
    --swatch-menutxt-general-color: var(--swatch-menutxt-light-color);
    --swatch-text-tertiary-color: var(--swatch-menutxt-light-color);
    --sidebar-links-text: 237, 233, 239;
    --body-font: 'DM Mono', monospace;
    --header-font: 'Share Tech Mono', monospace;
    --title-font: 'Share Tech Mono', monospace;
    --mono-font: 'Nova Mono', monospace;
}
#side-bar:hover::-webkit-scrollbar-thumb, #side-bar:focus::-webkit-scrollbar-thumb {
    background: rgb(0, 125, 250);
}
#side-bar:hover::-webkit-scrollbar-track, #side-bar:focus::-webkit-scrollbar-track {
    background: rgb(0, 20, 50);
}
hr {
    border-top: .063rem solid #007dfa;
    box-shadow: 0px 0px 5px 1px #007dfa;
    background-color: #007dfa;
}
.scp-image-caption {
    box-shadow: 0px 0px 5px 3px #007dfa;
}
.yui-content {
    border-color: var(--swatch-primary-darker);
    box-shadow: 0px 0px 5px 1px #007dfa;
}
.yui-navset .yui-nav li, .yui-navset .yui-navset-top .yui-nav li {
    box-shadow: 0px 0px 5px 1px #007dfa;
}
.yui-navset .yui-nav a:focus, .yui-navset .yui-nav a:hover {
    background-color: rgba(0, 125, 250, 0.3);
}
.yui-navset .yui-nav .selected a {
    background-color: rgba(0,125,250, 0.3);
}
body::-webkit-scrollbar-thumb, html::-webkit-scrollbar-thumb {
    background: rgba(0, 125, 250);
}
.page-rate-widget-box {
   box-shadow: 0px 0px 5px 1px #007dfa;
}
.scp-image-block.block-right {
   box-shadow: 0px 0px 5px 3px #007dfa;
}
#search-top-box-form>input {
   box-shadow: 0px 0px 5px 1px #007dfa;
}
#top-bar div.mobile-top-bar>ul>li:hover, #top-bar div.top-bar>ul>li:hover {
    background-color: black;
}
table.wiki-content-table th {
    background: rgb(0, 50, 125);
}
table.wiki-content-table th, table.wiki-content-table tr {
    box-shadow: 0px 0px 5px 1px #007dfa;
}
blockquote {
    box-shadow: 0px 0px 5px 4px #007DFA;
}
#header::before {
    background-size: auto 9rem;
    opacity: 1;
}
#search-top-box {
    margin-top: -1.50rem;
}
div#container-wrap {
    background: url("http://backrooms-wiki.wdfiles.com/local--files/theme%3Arepository/background.gif"), rgb(0, 0, 0);
    background-repeat: repeat-x;
    background-size: auto 11.25rem, 100vw calc(100vh - 150px);
}
#header h1 a::before, #header h2 span::before {
    text-shadow: none;
    font-family: 'Share Tech Mono';
}
@media only screen and (min-width: 769px) {
#main-content::after {
    background-image: url("http://backrooms-wiki.wdfiles.com/local--files/theme%3Arepository/sidebar-tab.svg");
    background-size: 0.95rem 12.875rem;
}
#main-content::before {
    border-right: 2px solid rgb(0, 125, 250);
}
}
#edit-page-textarea, #lock-info, #edit-page-comments {
    background-color: rgb(0, 0, 0);
}
a, a:hover {
    color: rgb(0, 125, 250);
}
a:visited {
    color: rgb(125, 125, 125);
}
#search-top-box-form input[type=submit], #search-top-box-form input[type=submit]:focus, #search-top-box-form input[type=submit]:hover {
    background-color: black;
    box-shadow: 0px 0px 5px 1px #007dfa;
}
#search-top-box-form input[type=submit], #search-top-box-input:focus, #search-top-box-input:hover {
    background-color: rgb(0, 0, 50);
}
#search-top-box-form>input, #search-top-box-form>input[type=submit] {
    background-color: rgb(0, 0, 25);
}
#footer {
    background-color: rgb(0, 50, 100);
}
#top-bar div.mobile-top-bar>ul>li.sfhover>a:after, #top-bar div.mobile-top-bar>ul>li.sfhover>a:before, #top-bar div.mobile-top-bar>ul>li:hover>a:after, #top-bar div.mobile-top-bar>ul>li:hover>a:before, #top-bar div.top-bar>ul>li.sfhover>a:after, #top-bar div.top-bar>ul>li.sfhover>a:before, #top-bar div.top-bar>ul>li:hover>a:after, #top-bar div.top-bar>ul>li:hover>a:before {
    background-color: rgb(0, 125, 250);
}
#top-bar div.mobile-top-bar>ul>li:hover>a, #top-bar div.top-bar>ul>li:hover>a {
    background-color: rgba(0, 0, 0, 0.4);
}
div#page-options-bottom-2>a, div#page-options-bottom>a {
    background-color: rgba(0, 125, 250, 0.3);
}
div#page-options-bottom-2>a:active, div#page-options-bottom-2>a:hover, div#page-options-bottom>a:active, div#page-options-bottom>a:hover {
    background-color: rgba(0, 125, 250, 0.2);
}
.styled-quote {
    background-color: rgba(0,125,250,0.1);
    border-left: 0.5rem solid rgba(0, 125, 250, 1);
    padding: 0.1rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0px 0px 5px 1px #007dfa;
}
.lightblock {
    background-color: rgba(0, 125, 250, 0.4);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0px 0px 5px 1px #007dfa;
}
#header h2, #header h2 span, #header h2 span::before {
    top: 2.5rem;
}
```

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:repository)
