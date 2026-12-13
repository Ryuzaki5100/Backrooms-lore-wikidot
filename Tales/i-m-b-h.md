---
title: "The I.M.B.H."
slug: "i-m-b-h"
source_url: "https://backrooms-wiki.wikidot.com/i-m-b-h"
type: "Tales"
wiki_tags: ["_cc", "_licensebox", "featured", "group", "i.m.b.h."]
rating: 24
revision: 12
updated: "31 Oct 2026 07:29"
word_count: 6677
image: "media/_external/commons.wikimedia.org/7b3a2251cb-File-Craiova_-_Art_Museum_-_Interior_(28161212284).jpg"
aliases: ["The I.M.B.H.", "i-m-b-h"]
---

# The I.M.B.H.

> [!abstract] The I.M.B.H.
> **Type:** Tale · **Rating:** +24
> Updated 31 Oct 2026 · rev 12 · 30 min read
> **Tags:** `featured` · `group` · `i.m.b.h.`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/i-m-b-h)

> [!danger] Survival Difficulty
> **SURVIVAL DIFFICULTY: Educational**
>
> - Safe & Secure .
> - Constant Friendly Presence .
> - Contained Threats .

<details>
<summary>+ Theme Code</summary>

```
@import url(https://backrooms-wiki.wdfiles.com/local--code/component%3Apatch/1);

@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=EB+Garamond:ital,wght@0,400..800;1,400..800&family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=EB+Garamond:ital,wght@0,400..800;1,400..800&family=JetBrains+Mono:ital,wght@0,100..800;1,100..800&family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap');

:root {
    --theme-base: "black-highlighter";
    --theme-id: "IMBH";
    --theme-name: "IMBH";

    --logo-image: url("http://backrooms-sandbox-2.wikidot.com/local--files/xraggix/imbhlogov4.png");
    --header-height-on-desktop: 11rem;
    --header-title: "The I.M.B.H.";
    --header-subtitle: "History May Guide Us.";

    --body-font: 'EB Garamond', 'Georgia', serif;
    --header-font: 'Cormorant Garamond', 'Times New Roman', serif;
    --title-font: 'Montserrat', sans-serif;
    --mono-font: 'JetBrains Mono', monospace;

    --white-monochrome: 20, 17, 14;
    --pale-gray-monochrome: 48, 38, 32;
    --light-gray-monochrome: 48, 41, 35;
    --gray-monochrome: 75, 64, 55;
    --grey-monochrome:48, 41, 35;
    --black-monochrome: 228, 220, 205;
    --bright-accent: 145, 95, 35;
    --medium-accent: 115, 70, 25;
    --dark-accent: 90, 42, 14;
    --pale-accent:  228, 185, 140;
    --newpage-color 204, 102, 37;
    --alt-accent: 175, 120, 60;
    --legacy-accent: 185, 120, 50;
    --darker-legacy-accent: 85, 98, 120;
    --backrooms-yellow: 180, 130, 45;

    --swatch-text-secondary-color: var(--black-monochrome);
    --swatch-topmenu-border-color: 92, 74, 58;
    --swatch-topmenu-bg-color: 31, 25, 21;

    --link-color: 215, 125, 50;
    --hover-link-color: 240, 160, 80;
    --visited-link-color: 140, 90, 60;

    --background-gradient-distance: 0rem;

    --gradient-header: linear-gradient(to top,
      rgb(var(--legacy-accent)) 0%,
      rgb(var(--darker-legacy-accent)) 0%
   );
    --diagonal-stripes: linear-gradient(transparent 0);
}

#header {
    --swatch-headerh1-color: 240, 230, 210;
    --swatch-headerh2-color: 240, 230, 210;
}

#container {
    background-color: #5a2a0e;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='77' height='107' viewBox='0 0 77 107'%3E%3Cg fill-rule='evenodd'%3E%3Cg id='stamp-collection' fill='%23916023' fill-opacity='0.29'%3E%3Cpath d='M46 101a5 5 0 0 1 5 5h5a5 5 0 0 1 10 0h5a5 5 0 0 1 5-5v-5a5 5 0 0 1 0-10v-5a5 5 0 0 1 0-10v-5a5 5 0 0 1 0-10v-5a5 5 0 0 1 0-10v-5a5 5 0 0 1 0-10v-5a5 5 0 0 1 0-10V6a5 5 0 0 1-5-5h-5a5 5 0 0 1-10 0h-5a5 5 0 0 1-10 0h-5a5 5 0 0 1-10 0h-5a5 5 0 0 1-10 0H6a5 5 0 0 1-5 5v5a5 5 0 0 1 0 10v5a5 5 0 0 1 0 10v5a5 5 0 0 1 0 10v5a5 5 0 0 1 0 10v5a5 5 0 0 1 0 10v5a5 5 0 0 1 0 10v5a5 5 0 0 1 5 5h5a5 5 0 0 1 10 0h5a5 5 0 0 1 10 0h5a5 5 0 0 1 5-5zm15-2a7 7 0 0 0-6.71 5h-1.58a7 7 0 0 0-13.42 0h-1.58a7 7 0 0 0-13.42 0h-1.58a7 7 0 0 0-13.42 0H7.71A7.01 7.01 0 0 0 3 99.29v-1.58a7 7 0 0 0 0-13.42v-1.58a7 7 0 0 0 0-13.42v-1.58a7 7 0 0 0 0-13.42v-1.58a7 7 0 0 0 0-13.42v-1.58a7 7 0 0 0 0-13.42v-1.58A7 7 0 0 0 3 9.29V7.71A7.02 7.02 0 0 0 7.71 3h1.58a7 7 0 0 0 13.42 0h1.58a7 7 0 0 0 13.42 0h1.58a7 7 0 0 0 13.42 0h1.58a7 7 0 0 0 13.42 0h1.58A7.02 7.02 0 0 0 74 7.71v1.58a7 7 0 0 0 0 13.42v1.58a7 7 0 0 0 0 13.42v1.58a7 7 0 0 0 0 13.42v1.58a7 7 0 0 0 0 13.42v1.58a7 7 0 0 0 0 13.42v1.58a7 7 0 0 0 0 13.42v1.58a7.01 7.01 0 0 0-4.71 4.71h-1.58A7 7 0 0 0 61 99zM12 12h53v83H12V12zm51 81H14V14h49v79z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    background-repeat: repeat;
    background-attachment: fixed;
    background-size: 6em;
}

#main-content{
    background:#1F1915;
    border: #5C4A3A solid 1px;
    box-shadow: 5px 8px 24px rgba(0, 0, 0, 0.65);
    margin-top: 2em;
    margin-bottom: 5em;
    padding: 1.3em;
}

#side-bar .side-block div a img {
    filter: grayscale(100%);
}

#side-bar .heading p {
    color: rgb(var(--legacy-accent));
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
    background-color: transparent
}

#header::before {
    content: "";
    position: absolute;
    height: 93%;
    width: 100%;
    left: 0;
    top: 0;
    background-image: var(--logo-image);
    background-size: auto 13rem;
    background-position: center;
    background-repeat: no-repeat;
    opacity: 0.9;
}

#header h1, #header h1 a {
    position: absolute;
    top: 1.9rem;
    margin: 0;
    width: 100%;
    display: flex;
    justify-content: center;
    z-index: 0;
}

#header h2, #header h2 span, #header h2 span::before {
    position: absolute;
    top: 2.7rem;
    margin: 0;
    width: 100%;
    display: flex;
    justify-content: center;
}

#header h1 a::before, #header h2 span::before {
    text-shadow: .063rem 0.1rem 0.1rem #0c0c0c;
}

h1, h2, h3, h4, h5, h6 {
    color: rgb(var(--legacy-accent));
}

table.wiki-content-table th {
    color: rgb(var(--black-monochrome));
}

#login-status {
    color: rgb(var(--legacy-accent));
}

#login-status a {
    color: rgb(var(--legacy-accent));
}

#search-top-box input.empty {
    color: rgb(var(--legacy-accent));
}

#search-top-box input.text {
    color: rgb(var(--legacy-accent));
}

a.newpage {
    background: transparent;
    text-decoration: none
}

#page-title {
    color: rgb(var(--legacy-accent));
}

#top-bar div.mobile-top-bar > ul > li > a,
#top-bar div.top-bar > ul > li > a,
#top-bar div.mobile-top-bar > ul > li > ul > li > a,
#top-bar div.top-bar > ul > li > ul > li > a {
    color: white;

}

#main-content a:not([href*="javascript"], .footnoteref, :has(.image)):is(:hover, :focus)::before {
    content: "> ";
}

  #page-title {
    animation-delay: 0s;
}

:root {
   --fade-in-delay: 0.1s;
}

body #content-wrap .yui-navset .yui-nav .selected a {
    color: unset !important;
}

#page-content > :nth-child(1) { animation-delay: calc(1 * var(--fade-in-delay)); }
#page-content > :nth-child(2) { animation-delay: calc(2 * var(--fade-in-delay)); }
#page-content > :nth-child(3) { animation-delay: calc(3 * var(--fade-in-delay)); }
#page-content > :nth-child(4) { animation-delay: calc(4 * var(--fade-in-delay)); }
#page-content > :nth-child(5) { animation-delay: calc(5 * var(--fade-in-delay)); }
#page-content > :nth-child(6) { animation-delay: calc(6 * var(--fade-in-delay)); }
#page-content > :nth-child(7) { animation-delay: calc(7 * var(--fade-in-delay)); }
#page-content > :nth-child(8) { animation-delay: calc(8 * var(--fade-in-delay)); }
#page-content > :nth-child(9) { animation-delay: calc(9 * var(--fade-in-delay)); }
#page-content > :nth-child(10) { animation-delay: calc(10 * var(--fade-in-delay)); }
#page-content > :nth-child(11) { animation-delay: calc(11 * var(--fade-in-delay)); }
#page-content > :nth-child(12) { animation-delay: calc(12 * var(--fade-in-delay)); }
#page-content > :nth-child(13) { animation-delay: calc(13 * var(--fade-in-delay)); }
#page-content > :nth-child(14) { animation-delay: calc(14 * var(--fade-in-delay)); }
#page-content > :nth-child(15) { animation-delay: calc(15 * var(--fade-in-delay)); }
#page-content > :nth-child(n+15) { animation-delay: calc(16 * var(--fade-in-delay)); }

:is(.lightblock, .light-styled-quote, .light-logoblock, .light-border-logoblock, .light-borderblock, .light-titleblock) {
    --link-color: 255, 215, 115;
    --hover-link-color: 255, 240, 180;
    --newpage-color: 255, 209, 220;
    --visited-link-color: 255, 209, 220;
}

:is(.styled-quote, .alt-borderblock, .light-featurebox, .light-featureflavor, .light-newsbox){
    --link-color: 255, 240, 160;
    --hover-link-color: 255, 255, 255;
    --newpage-color: 255, 209, 220;
    --visited-link-color: 190, 245, 210;
}

#page-content .licensebox .collapsible-block-link, #page-content .licensebox .collapsible-block-link:hover {
    color: rgb(var(--link-color));
}

#login-status #account-options ul li > a::before {
    background-color: rgb(var(--swatch-secondary-color));
}

.printuser a:first-of-type:hover::before {
    content: none;
}

.code {
    background-color: rgb(var(--swatch-tertiary-color));
}

.sd-container {
    --sd-text:255,255,255;
    --sd-border:var(--legacy-accent);
    --sd-bullets:var(--legacy-accent);
    --sd-symbol:var(--white-monochrome);
}

@keyframes fadeIn {
    from {
      opacity: 0;
      transform: translate(0,30px);
    }
    to {
      opacity: 1;
      transform: translate(0,0);
    }
}

@media screen and (prefers-reduced-motion: no-preference) {
    #page-title, #breadcrumbs, #page-content > * {
      animation-name: fadeIn;
      animation-duration: 1s;
      animation-iteration-count: 1;
      animation-timing-function: ease-out;
      animation-fill-mode: backwards;
    }
}

@media only screen and (max-width: 56.25rem) {
    #header::before {
        background-size: auto 9rem;
        height: 99%;
    }

    #header h1, #header h1 a {
        top: 1rem
    }

    #header h2, #header h2 span, #header h2 span::before {
        top: 1.8rem;
    }

}

@media only screen and (min-width: 56.25rem) {

#extrac-div-2 {
    display: block;
    height: calc(1.875rem - 2px);
    width: 100%;
    position: absolute;
    top: calc(var(--header-height-on-desktop) + 1px);
    left: 0;
    background: #1F1915;
    border-top: #5C4A3A solid 1px;
    border-bottom: #5C4A3A solid 1px;
    box-shadow: 5px 8px 24px rgba(0, 0, 0, 0.65);
}
}

html {
  scrollbar-color: rgb(var(--bright-accent)) rgb(var(--grey-monochrome));
}

blockquote {
    box-shadow: 0.05rem 0.1rem 0.3rem rgba(90, 20, 20,.25);
}

.styled-quote {
    background-color:rgb(var(--bright-accent));
    border-left: 0.5rem solid rgba(var(--grey-monochrome));
    padding: 0.1rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.light-styled-quote {
    background-color:rgb(var(--darker-legacy-accent));
    border-left: 0.5rem solid rgba(var(--legacy-accent));
    color:rgb(var(--black-monochrome));
    padding: 0.1rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.darkblock {
    background-color:rgb(var(--white-monochrome));
    color:rgb(var(--black-monochrome));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.block {
    background-color:rgb(var(--grey-monochrome));
    color:rgb(var(--black-monochrome));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.lightblock {
    background-color:rgb(var(--darker-legacy-accent));
    color:rgb(255, 255, 255);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
    color: rgb(var(--black-monochrome));
}

.borderblock {
     background-color:rgb(var( --grey-monochrome));
     color:rgb(255, 255, 255);
     padding: 0.01rem 1rem;
     margin: 0.5rem 0 0.5rem 0.25rem;
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     border: solid 0.3rem rgb(var(--bright-accent));
 }

.alt-borderblock {
     background-color:rgb(var(--bright-accent));
     color:rgb(255, 255, 255);
     padding: 0.01rem 1rem;
     margin: 0.5rem 0 0.5rem 0.25rem;
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     border: solid 0.3rem rgb(var(--grey-monochrome));
 }

.light-borderblock {
     background-color:rgb(var( --darker-legacy-accent));
     color:rgb(255, 255, 255);
     padding: 0.01rem 1rem;
     margin: 0.5rem 0 0.5rem 0.25rem;
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     border: solid 0.3rem rgb(var(--legacy-accent));
 }

.border-logoblock{
     padding: 0.01rem 1rem;
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     color:rgb(255, 255, 255);
     margin: 0.5rem 0 0.5rem 0.25rem;
     display: block;
     position: relative;
     background-color: rgb(var(--grey-monochrome));
     border: solid 0.3rem rgb(var(--bright-accent));
}

.border-logoblock::after{
     content: "";
     float: center;
     border: solid 2px #0000;
     background: url(http://backrooms-sandbox-2.wikidot.com/local--files/xraggix/imbhlogov3.png) center/20% no-repeat;
     opacity: 0.25;
     top: 0;
     left: 0;
     bottom: 0;
     right: 0;
     position: absolute;
     z-index: 1;
     pointer-events: none;
}

 .light-border-logoblock{
     padding: 0.01rem 1rem;
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     color:rgb(255, 255, 255);
     margin: 0.5rem 0 0.5rem 0.25rem;
     display: block;
     position: relative;
     background-color: rgb(var(--darker-legacy-accent));
     border: solid 0.3rem rgb(var(--legacy-accent));
}

.light-border-logoblock::after{
     content: "";
     float: center;
     border: solid 2px #0000;
     background: url(http://backrooms-sandbox-2.wikidot.com/local--files/xraggix/imbhlogov3.png) center/20% no-repeat;
     opacity: 0.25;
     top: 0;
     left: 0;
     bottom: 0;
     right: 0;
     position: absolute;
     z-index: 1;
     pointer-events: none;
}

.logoblock{
     padding: 0.01rem 1rem;
     color:rgb(255, 255, 255);
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     margin: 0.5rem 0 0.5rem 0.25rem;
     display: block;
     position: relative;
     background-color: rgb(var(--grey-monochrome));
}

.logoblock::after{
     content: "";
     float: center;
     border: solid 2px #0000;
     background: url(http://backrooms-sandbox-2.wikidot.com/local--files/xraggix/imbhlogov3.png) center/20% no-repeat;
     opacity: 0.25;
     top: 0;
     left: 0;
     bottom: 0;
     right: 0;
     position: absolute;
     z-index: 1;
     pointer-events: none;
}

.light-logoblock{
     padding: 0.01rem 1rem;
     color:rgb(255, 255, 255);
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
     margin: 0.5rem 0 0.5rem 0.25rem;
     display: block;
     position: relative;
     background-color: rgb(var(--darker-legacy-accent));
}

.light-logoblock::after{
     content: "";
     float: center;
     border: solid 2px #0000;
     background: url(http://backrooms-sandbox-2.wikidot.com/local--files/xraggix/imbhlogov3.png) center/20% no-repeat;
     opacity: 0.25;
     top: 0;
     left: 0;
     bottom: 0;
     right: 0;
     position: absolute;
     z-index: 1;
     pointer-events: none;
}

.titleblock {
     background-color: rgb(var(--grey-monochrome));
     color:rgb(var(--black-monochrome));
     padding: 0.5rem 1rem 0.10rem;
     margin: 1.5rem 0rem 0.5rem 0rem;
     box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.5);
     border: solid rgb(var(--bright-accent)) 2px;
}

.titlebox{
    color: rgb(var(--grey-monochrome));
    position: relative;
    top: -1.6rem;
    background-color: rgb(var(--bright-accent));
    padding: 0.25rem 1rem;
    line-height: 0.1rem;
}

.light-titleblock {
    background-color: rgb(var(--darker-legacy-accent));
    color:rgb(var(--black-monochrome));
    padding: 0.5rem 1rem 0.10rem;
    margin: 1.5rem 0rem 0.5rem 0rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.5);
    border: solid rgb(var(--legacy-accent)) 2px;
}

.light-titlebox{
    color: rgb(var(--darker-legacy-accent));
    position: relative;
    top: -1.6rem;
    background-color: rgb(var(--legacy-accent));
    padding: 0.25rem 1rem;
    line-height: 0.1rem;
}

.border-block {
    background-color:rgb(var(--grey-monochrome));
    color:rgb(255, 255, 255);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
    border: solid 0.3rem rgb(var(--gray-monochrome));
 }

.featurebox{
    padding:0 0.5rem;
    margin:1rem 0;
    background:#2B231D;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #5C493B;
    box-sizing:border-box;
}

.featureflavor{
    padding:0 0.5rem;
    margin:0.5rem 0;
    background:#382E27;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #705948;
    box-sizing:border-box;
    transition:0.2s;
}

.newsbox{
    padding:1px 1rem;
    margin:1rem 0;
    background: linear-gradient(90deg, rgba(74,61,51,1) 0%, rgba(43,35,29,0) 100%);
    border-radius:0.8rem;
}

.light-featurebox{
    padding:0 0.5rem;
    margin:1rem 0;
    background:#4A1C16;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #D97736;
    box-sizing:border-box;
}

.light-featureflavor{
    padding:0 0.5rem;
    margin:0.5rem 0;
    background:#9E4722;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #33120E;
    box-sizing:border-box;
    transition:0.2s;
}

.light-newsbox{
    padding:1px 1rem;
    margin:1rem 0;
    background: linear-gradient(90deg, rgba(107,36,26,1) 0%, rgba(74,28,22,0) 100%);
    border-radius:0.8rem;
}

.dark-featurebox{
    padding:0 0.5rem;
    margin:1rem 0;
    background:#181B1E;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #8A857B;
    box-sizing:border-box;
}

.dark-featureflavor{
    padding:0 0.5rem;
    margin:0.5rem 0;
    background:#2B333D;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #14171A;
    box-sizing:border-box;
    transition:0.2s;
}

.dark-newsbox{
    padding:1px 1rem;
    margin:1rem 0;
    background: linear-gradient(90deg, rgba(62, 80, 100, 0.95) 0%, rgba(43, 51, 61, 0.2) 100%);
    border-radius:0.8rem;
}

.yellow-featurebox{
    padding:0 0.5rem;
    margin:1rem 0;
    background:#8C7027;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #EAE3D2;
    box-sizing:border-box;
}

.yellow-featureflavor{
    padding:0 0.5rem;
    margin:0.5rem 0;
    background:#A68530;
    border-radius:0.6rem;
    box-shadow: 0px 0px 3px;
    border: 1.75px solid #EAE3D2;
    box-sizing:border-box;
    transition:0.2s;
}

.yellow-newsbox{
    padding:1px 1rem;
    margin:1rem 0;
    background: linear-gradient(90deg, rgba(140,112,39,1) 0%, rgba(115,89,30,0) 100%);
    border-radius:0.8rem;
}
```

</details>

---

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[i-m-b-h|The I.M.B.H.]]" by XRaggiX, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[i-m-b-h|https://backrooms-wiki.wikidot.com/i-m-b-h]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/i-m-b-h">The I.M.B.H.</a>" by XRaggiX, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/i-m-b-h">https://backrooms-wiki.wikidot.com/i-m-b-h</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

> **Name:** Craiova - Art Museum - Interior (28161212284).jpg
> **Author:** Ștefan Jurcă
> **License:** [CC-BY-SA-2.0](https://creativecommons.org/licenses/by/2.0/deed.en)
> **Source Link:** [https://commons.wikimedia.org/wiki/File:Craiova_-_Art_Museum_-_Interior_%2828161212284%29.jpg](media/_external/commons.wikimedia.org/7b3a2251cb-File-Craiova_-_Art_Museum_-_Interior_(28161212284).jpg)

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>



> [!quote] Excerpt
> **The Interdimensional Museum of Backrooms History**
> *Welcomes You!*

## **Our Purpose, Our Beliefs**

We, the Interdimensional Museum of Backrooms History, firmly believe that without understanding the past and the present, there's no future to build. In a realm defined by the loss of knowledge in favor of chaos, humanity cannot endure. This is the ideal that brought our founding fathers to establish, inside [[level-216|Level 216]], the first core of a group whose task was collecting and cataloging as much as possible about the strange world we inhabit.

Yet, the gathered knowledge must not stay private. Unlike other organizations, we strive to make our findings public and available to all who inhabit this dimension. Our archives remain open to the public, with the only requirement being visiting our locations in person. We hope that one day everyone will be able to rest easy with a better understanding of the world around them.

Since our founding, the I.M.B.H. has supported the development of a common understanding of history, aiding both groups and private citizens. Due to the nature of our objective, our organization follows a doctrine that some have named "active neutrality." We engage and cooperate with all factions alike, providing a place of dialogue and cooperation while remaining unaligned towards any inter-faction conflicts. Our doctrine has brought real change to our dimension as a whole, leading to results that will last long-term.

## **Our History**

Unlike younger groups like the M.E.G., the I.M.B.H. started its journey in 1940s Italy, when it officially entered the Axis forces during the Second World War. Like many other countries, Italy had a problem: defending its cultural heritage from the bombings. As a result, numerous task forces of historians and museum curators were assembled.

![[media/the-i-m-b-h-rewrite-no-one-expected/montecassino.jpg|A black and white picture of the ruins of a bombing taken from downhill. Only the broken walls of the abbey are visible.]]

*What remains of the Montecassino Abbey after the bombings*

On February 15, 1944, an aerial strike hit the Montecassino Abbey, decimating its refugee population. Amidst the chaos of the collapsing abbey, a rupture opened a no-clip spot. As the ceiling of the church collapsed on itself, a group of curators, clutching crates of manuscripts, artifacts, and cataloging equipment, fell through, entering Level 1. During the subsequent 6 years, they navigated the Backrooms while keeping their salvaged artifacts inside a temporary base they set up in the Habitable Zone. Recognizing that humanity within the Backrooms faced constant conflict over resources and was drawn towards forgetting its history, they decided to establish a safe haven for memory and collaboration.

After defining a safe path to Level 216, they founded in February 1950 the Interdimensional Museum of Backrooms History[^1]. The group's foundation was supported by numerous factions that, while being very distinct from each other and sometimes even enemies, understood the importance of the Museum. This led to the signing of the Multilateral Security Agreement in October 1950, where the I.M.B.H.'s security was granted by different groups in moments of need, while also declaring the Museum a neutral territory. As years went by, various groups decided to enter and exit the agreement after their founding, arriving as of 2026 at 12+ members.

In its formative years, with aid coming from Level 11's Capital and the United Voyagers' Society, the group strove towards the double objective of history preservation and humanitarian relief. We welcomed lost wanderers to our Museum for aid and provided pamphlets on how to survive in crossroads like the [[manila-room|Manila Room]].

Yet as the years came by, external support dwindled, and by the mid-1970s we were forced to pivot our focus only on the fundamental aspects that could be sustained with the resources we could obtain inside level 216. Entering the 21st century, the I.M.B.H. managed to become the biggest historical and scientific research-based group in the Backrooms, dedicated to unearthing the past before it fades into the void.

Or, as our motto affirms:

### **Preserving memory, defying oblivion.**




## **Our Divisions**



<details>
<summary>Records and Cataloging</summary>

![[media/i-m-b-h/records.jpg|An aged picture of a wall of file card cabinets. A woman is showing a man the interior of one of those cabinets.]]

*The earliest version of our archives.*

Kickstarted by the few historical books recovered from the Montecassino Abbey bombing by the Museum curator Leonardo Schneider, today the Records and Cataloging Division stands as the central nervous system of the I.M.B.H. What began in 1950 as a set of textbooks regarding [[level-1|Level 1]] has evolved into one of the largest repositories of history and research in the Backrooms, with the earliest data coming from 4000 B.C.

Under the directorship of Dr. G. McGilligan, today the division oversees 2 main archiving methodologies. First, managing the physical copies within level 216, which encompasses Frontrooms literature, notebooks, handwritten travel journals from wanderers, photos, diplomatic treaties, and written texts recovered in archeological sites. Secondly, maintaining digital networks of data inside the Charles Darwin Research Centre on Level 11, including scans of levels and artifacts, videos of level explorations, and relevant interviews.

</details>
<details>
<summary>Biology and Anthropology</summary>

![[media/i-m-b-h/lab.jpg|A science laboratory: a young man can be seen standing near a series of jars containing chemical fluids.]]

*The first established laboratory of our Museum.*

Based on the comparative studies of Dr. Eleonora Olivieri, the Biology and Anthropology Division works in the field of collecting information regarding creatures and cultures found within The Backrooms. While its early research was mainly based on the evolution of human cultures displaced into the Backrooms, the division later evolved into a scientific wing focused on analyzing living environments, entities, and civilizations.

Now spearheaded by Dr. B. Williams, this division dabbles directly in level exploration in order to conduct field research. The Biology and Anthropology division actively works with other relevant groups, such as [[the-m-e-g|the M.E.G.]] and [[the-kalag-institute|the Kalag Institute]], on expeditions and research.

</details>
<details>
<summary>Archaeology</summary>

![[media/i-m-b-h/arc.jpg|3 men excavating a site. One of them is holding a piece of paper, while the other checks the newly excavated hole.]]

*An archaeological excavation inside Level 51 . It was the first of many expeditions that led us to transform the level into a touristic historic site.*

Between all of them, the history of the Archaeology Division is probably the most complicated. This is due to the role of its founder, Umberto Sarti, husband of Eleonora Olivieri, and notorious for his "controversial" archeological methods that today would fall under the practice of "tomb raiding". With the excuse of collecting artifacts for the Museum and giving rightful representation to underrepresented cultures, Sarti broke the archaeology ethical code by stripping ruins of structural components, desecrating burial sites, and confiscating cultural relics from their current owners. After the practice was contested in the early 60s, he was removed from his charge, and the I.M.B.H. leadership was reorganized, as he was the official owner of the group at the time.

Nowadays, the division is headed by a board of different archaeologists, and it is known as the most hazardous of them all, as partaking in it means exploring a variety of uncharted levels in order to uncover and collect artifacts and ruins of civilizations. Those within this division are known for their caution when working, being gentle and methodical with field research. Some of those members are also trained in combat and medicine, considering the constant possibility of entity and human attacks.

</details>
<details>
<summary>Education</summary>

![[media/i-m-b-h/lecture.jpg|An university hall.]]

*One of the halls inside level 216.1*

The Educational Division was founded much later in the Museum's life, as it sought to foster a new generation of historians to replenish its ranks. At the start, it was headed by a young Polish monk from Montecassino, Brother Stanislav Kamiski. The division was established within a series of cramped halls inside level 216, but as the number of students grew, the need for a new space started to become more and more relevant.

The displacement happened as [level 216.1](https://backrooms-wiki.wikidot.com/level-216-1) was discovered. Today, directed by Dean Yan Li, the division has become one of the most important institutions of higher learning inside the Backrooms, where many of the highest-ranking researchers and officials of the most relevant groups have studied.

</details>
<details>
<summary>Public Relations</summary>

![[media/i-m-b-h/diplomacy.jpg|3 men posing for a picture, smiling. They are in front of a series of diplomatic documents.]]

*The diplomatic meeting that gave birth to the Multilateral Agreement*

Public Relations is the Museum's primary connection with the outside world. Unlike the others, this division doesn't have a founder, as it was created by a board composed of all the division directors. It was under this board that the I.M.B.H. signed many of its first treaties with other groups and obtained much of its original external support. When the original founders of the divisions left their positions, the new leaders decided to assign an independent lead directly, which today is given to Professor I. Tran.

Public Relations has permanent representatives in all groups and can be found in both the Charles Darwin Research Center and the Museum. Whenever the public has requests or questions, Public Relations is usually the first to respond.

</details>

## **Our Leadership**

After the 1960 leadership crisis and the removal of our former leader, Umberto Sarti, the governing structure of the I.M.B.H. has been reorganized in a collegial manner:

- The Curatorial Senate became the main player with the most decision-making power. It's composed of the heads of the divisions, representatives from all our bases, and veteran members. By voting, the Senate makes decisions on public relations, deliberates on the opening or closing of new outposts, and unanimously approves the acquisition of historical artifacts to avoid a "second Sarti case."

- The Chief Curator is a rotating charge voted by the Curatorial Senate every 6 years with a 3-mandate limit. The Curator decides which rooms to open to the public and which exhibits to close; he coordinates the internal look and structure of the exhibits and reviews all academic papers before publication.

- The Secretariat is headed by the leader of the Public Relations Division. It deals with the management of external missions, relations with other groups, the signing of new treaties, and generally relieving researchers of faction politics.

- The Ethics Committee is an institution deployed after the 60s scandal. Like the Chief Curator, it is chosen by the Senate and has the right to veto any archaeological expedition if it doesn't respect the archaeology ethical code.

## **The Grand Museum**

Since our foundation, the Museum inside Level 216 has been our main base. The structure of the reception and halls is neoclassical, made out of travertine and dark walnut, but all the different sectors and exhibitions have been restructured to have a look connected to what they represent. Before our arrival, the building was a chaotic mess of no-clipping artifacts coming from the past, present, and future of Backrooms and Frontrooms history. Going from eighteenth-century naval fragments to Cola bottles dating to the XXVII century, mixed with organic fossils from the late Pleistocene and manuscripts from the first Egyptian dynasties. The first couple of years of occupation required continuous reorganization and cataloging to transform that chaotic Museum into a usable space.

![[media/i-m-b-h/Museum.jpg|an angle of a vast, neoclassic-style museum room. Multiple white statues of women can be seen lined near the walls.]]

*One of the halls of the neoclassical area of the Grand Museum.*

As of today, 70% of the usable Museum structure[^2] is used for galleries open to the public at all times. 20% is instead reserved only for I.M.B.H. researches, as it is the place of our laboratories, offices, and restoration chambers.

The remaining 10% has instead been converted into a residential quarter for the 200 permanent Museum staffers and researchers, together with their families. What were once Museum halls have been transformed thanks to [[object-32|Reality Fresheners]] into private rooms, a canteen, an infirmary, and small recreational spaces. While the workers rarely stay in those spaces, as they are mainly caught up in work, a sense of community has managed to arise. Communal events and gatherings have become the norm over the years for those who decided to dedicate their lives to research and maintenance of the Museum.




> [!abstract] Document
> # Our Second Home
>
> ![[media/the-i-m-b-h-rewrite-no-one-expected/CD%20centre.jpg|A small building made of bricks. The background sky is grey, and the street is empty.]]
>
> *The building that contains the Charles Darwin Center.*
>
> The Charles Darwin Research Center is a gated brick building found inside the [[level-11|Endless City]]. As of today, visits there are strictly prohibited unless prior clearance is given by the Public Relations Division. This is due to the nature of the base, which does not house any gallery or showing but instead contains our most modern laboratories for anthropological and biological studies. It was founded by Dr. B. Williams in 1972 after the Museum's research started requiring a dedicated space for more science-specific studies. The base does not have any housing, as its workers prefer living inside other spaces in level 11 or in other levels altogether.
>
> Similarly to the Museum, diplomatic custom has transformed the Darwin Center into a de facto neutral zone within Level 11, a status that over time has prompted political dissidents and controversial researchers to invoke the right of asylum within its walls. This protection does not, however, imply complete impunity: the institution does not recognize asylum for individuals indicted for unjustified crimes or sabotage against settlements. Bilateral agreements signed with group authorities provide for joint judicial commissions. If the evidence against the suspect is proven, the right to asylum is no longer granted, and the refugee is handed over.

## Our Works and Collaborations



<details>
<summary>The Remains of the Leaders</summary>

After the demise of the Leaders, a group that was once a great ally of ours, and the destruction of their home level, we took on the task of studying and locating its shattered remains in collaboration with the [M.E.G.](https://backrooms-wiki.wikidot.com/m-e-g)

During this research, we focused mainly on understanding and researching the so-called [[entity-380|Administrative Sentinel Constructs]], understanding their biology, behaviors, and role inside fragments of [[level-600|Level 600]]. This brought our focus to two main levels: [[level-214|Level 214]] and [[level-678|Level 678]].

</details>
<details>
<summary>BackOS</summary>

One of our biggest successes was the discovery of [[object-94|BackOS]], the operating system on which the majority of Backrooms systems run. This then led us to understand the role of BackNET, the infrastructure that all the [[object-21|Wi-Fis]] connect to.

The most important milestone in this research was the establishment in 1984, in collaboration with other relevant factions of the time, of the General Public Database, made accessible for everyone via the Back OS's native search engine.

Our struggles were later better organized under the guise of the Coalition for Digital Research in 1995 as a means to better streamline and understand BackOS and its secrets. After a series of unfortunate events, in 2021 the Coalition was disbanded, and all its files were made accessible to the public by [the Ariane Circle](https://backrooms-wiki.wikidot.com/the-ariane-circle) and us.

</details>
<details>
<summary>The Manila Room</summary>

As already stated above, one of our main objectives after the foundation of the I.M.B.H. was humanitarian aid. The [[manila-room|Manila Room]] is probably the best example of our activity in that field.

Firstly discovered by Mary Mitchell—one of the founding members of the Museum—the Manila Room became the starting point of a designed "safe" path that would guide freshly-noclipped wanderers to our Museum. Inside the room, we set up information brochures. Upon arrival, refugees received basic medical care, temporary accommodation, and an initial introduction to the Backrooms.

In 1973, following the passing of Mary "Manila" Mitchell and the gradual loss of external support, the room program was decommissioned.

</details>
<details>
<summary>The Fertile Grounds</summary>

[[level-108|Level 108]] is the place where one of our secondary bases, the Biology and Anthropology Department Outpost K3, is located. As its name already states, the base works mainly on the scientific study of the strange environment and mutated specimens that inhabit the level.

The base is also used as a home base to then reach other arachaeologically relevant levels, as it is well connected to areas where ancient civilizations once thrived.

</details>
<details>
<summary>Phantom Sounds</summary>

The same Mary Mitchell who was behind the discovery of the Manila Room was the first person to officially recount the so-called [[phenomenon-27|Phantom Sounds]]. More official research on them was only started afterward, in 1993, after an alert from the population of [[level-179|Level 179]].

The study and research on Phantom Sounds would later result in the creation of an official archive gallery.

</details>
<details>
<summary>Other Works and Researches</summary>

- As part of a project to understand mostly overlooked and trivial entities, in 1997 Zoological Assistant A. Quinn researched the behavior of [[entity-250|the Wheelfolk]].

- After independently verifying and compiling multiple interviews with those who visited [[level-956|Level 956]], independent contractors and professional researchers were tasked with conducting research within. The objective was to understand its biology, structure, and the true nature of its entities.

- The gathering of ancient stone tablets and the so-called [[object-52|Herald of Y'an'Kụ]] pertaining to an ancient civilization that inhabited our dimension during the times of the Lost, which aided them in massive conflicts.

- The exploration and research of the [[level-255|Death Factory]] by Dr. I. Bin-Salman, understanding its biological inner workings.

</details>

## **How to Reach Us:**

As of right now, we can only be physically reached via our main museum entrance, as it is our only base open to visitors. Anyone trying to reach other locations without permission will be turned away and redirected to the museum. There, one can turn in at any moment[^3] at the location, visiting our archives, seeing our exhibits, and speaking to our researchers personally.

Digitally, you can reach us at moc.liamsmoorkcab|ude.HfoMB#moc.liamsmoorkcab|ude.HfoMB. There, we can answer any questions and schedule proper visits, both individually and with groups.

Other relevant contact information:

**Phone:** +11(0) 50-4624 (Darwin Center), +216 50-4624 (Museum of Backrooms History).

**Radio:** 146.216 MHz (primary frequency), HF 6.216 kHz (short waves).

---

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[i-m-b-h|The I.M.B.H.]]" by XRaggiX, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[i-m-b-h|https://backrooms-wiki.wikidot.com/i-m-b-h]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/i-m-b-h">The I.M.B.H.</a>" by XRaggiX, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/i-m-b-h">https://backrooms-wiki.wikidot.com/i-m-b-h</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

> **Name:** File:SC 337120 - Approach to Monte Cassino showing the excellent line of fire the Germans had. (52204326089).jpg
> **Author:** Signal Corps Archive
> **License:** Public Domain
> **Source Link:** [https://commons.wikimedia.org/wiki/File:SC_337120_-_Approach_to_Monte_Cassino_showing_the_excellent_line_of_fire_the_Germans_had._(52204326089).jpg](media/_external/commons.wikimedia.org/e58efec0cb-File-SC_337120_-_Approach_to_Monte_Cassino_showing_the_excellent_line_of_fire_the_Germans_had._(52204326089).jpg)

> **Name:** Fisk University, Students at Library Card Catalog
> **Author:** The U.S. National Archives
> **License:** Public Domain
> **Source Link:** [https://nara.getarchive.net/media/fisk-university-students-at-library-card-catalog-1585e9](https://nara.getarchive.net/media/fisk-university-students-at-library-card-catalog-1585e9)

> **Name:** The Science Laboratory - A black and white photo of a man behind a bar
> **Author:** Unknown
> **License:** Public Domain
> **Source Link:** [https://commons.wikimedia.org/w/index.php?search=Aspatria+Agricultural+College&title=Special%3AMediaSearch&type=image](https://commons.wikimedia.org/w/index.php?search=Aspatria+Agricultural+College&title=Special%3AMediaSearch&type=image)

> **Name:** File:6Opgraving ValkenburgZH vGiffenhoed&gravers 1941-43 RMO.jpg
> **Author:** Rijksmuseum van Oudheden
> **License:** CC-BY-SA 0.3
> **Source Link:** [https://commons.wikimedia.org/wiki/File:6Opgraving_ValkenburgZH_vGiffenhoed%26gravers_1941-43_RMO.jpg](media/_external/commons.wikimedia.org/b0713d5078-File-6Opgraving_ValkenburgZH_vGiffenhoed&gravers_1941-43_RMO.jpg)

> **Name:** Courant Institute of Math, New York University, 251 Mercer St., New York City. Auditorium, cross view
> **Author:** Library of Congress
> **License:** Public Domain
> **Source Link:** [https://picryl.com/media/courant-institute-of-math-new-york-university-251-mercer-st-new-york-city-auditorium-3a1da0](https://picryl.com/media/courant-institute-of-math-new-york-university-251-mercer-st-new-york-city-auditorium-3a1da0)

> **Name:** Photograph of Visit of Ambassador of ThailandAuditorium, cross view
> **Author:** The U.S. National Archives
> **License:** Public Domain
> **Source Link:** [https://nara.getarchive.net/media/photograph-of-visit-of-ambassador-of-thailand-58ceca](https://nara.getarchive.net/media/photograph-of-visit-of-ambassador-of-thailand-58ceca)

> **Name:** Brooklyn Institute of Arts and Sciences (Brooklyn Museum), dome room, Brooklyn, N.Y.
> **Author:** Library of Congress
> **License:** Public Domain
> **Source Link:** [https://picryl.com/media/brooklyn-institute-of-arts-and-sciences-brooklyn-museum-dome-room-brooklyn-75094a](https://picryl.com/media/brooklyn-institute-of-arts-and-sciences-brooklyn-museum-dome-room-brooklyn-75094a)

> **Name:** The DC Eagle Gay Leather Bar
> **Author:** David
> **License:** CC-BY-SA 2.0
> **Source Link:** [https://www.flickr.com/photos/65193799@N00/2948486851](https://www.flickr.com/photos/65193799@N00/2948486851)

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . While the adjective "interdimensional" may sound confusing in modern times, it must be noted that the choice was done according to historical circumstances. In fact, the leading exploration group of the time, the United Voyagers Society, referred to what we call today "levels" as "dimensions". After their demise in 1958, the naming convention fell short, but the naming of the group stuck to this day.
[^2]: 2 . A major part of its interior is still subject to constant no-clipping of artifacts, rendering it unusable.
[^3]: 3 . The front desk is open 24/7.

<details>
<summary>Credits & license</summary>

Info Original page written by RoseMonsignor Rewritten by XRaggiX Thanks to Greggita Mahayfaio , Br Miller , SkullDoggery and DrAkimoto for the valuable crit to the page! Greenlit by SkullDoggery . Close

</details>

<details>
<summary>Source & license</summary>

‡ Licensing / Citation ‡ Hide Licensing / Citation Cite this page as: " The I.M.B.H. " by XRaggiX, from the Backrooms Wiki . Source: https://backrooms-wiki.wikidot.com/i-m-b-h . Licensed under CC BY-SA-3.0 . _ + Embed citation as HTML - Embed citation as HTML "<a href="https://backrooms-wiki.wikidot.com/i-m-b-h">The I.M.B.H.</a>" by XRaggiX, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/i-m-b-h">https://backrooms-wiki.wikidot.com/i-m-b-h</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>. Name: Craiova - Art Museum - Interior (28161212284).jpg Author: Ștefan Jurcă License: CC-BY-SA-2.0 Source Link: https://commons.wikimedia.org/wiki/File:Craiova_-_Art_Museum_-_Interior_%2828161212284%29.jpg For more information about on-wiki content, visit the Licensing Master List .

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/i-m-b-h)
