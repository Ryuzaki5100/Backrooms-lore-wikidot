---
title: "Level 168 - \"The Wish Comes True\""
slug: "level-168"
source_url: "https://backrooms-wiki.wikidot.com/level-168"
type: "Levels"
wiki_tags: ["_licensebox", "_title", "action", "exterior", "field", "finite", "forested", "level", "meg-settlement", "mystery", "sd-class-1", "settlement", "temporal", "tragedy", "wish2026"]
rating: 21
revision: 21
updated: "23 Nov 2026 19:20"
level_class: "Class 1"
word_count: 11045
image: "media/level-168/168pba-medium.jpg"
aliases: ["Level 168 - \"The Wish Comes True\"", "level-168"]
---

# Level 168 - "The Wish Comes True"

> [!abstract] Level 168 - "The Wish Comes True"
> **Type:** Level · **Class 1** · **Rating:** +21
> Updated 23 Nov 2026 · rev 21 · 50 min read
> **Tags:** `action` · `exterior` · `field` · `finite` · `forested` · `level` · `meg-settlement` · `mystery` · `settlement` · `temporal` · `tragedy` · `wish2026`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/level-168)

```
:root {
    --lh-red: #c0392b;
    --lh-blue: #2980b9;
    --lh-green: #27ae60;
    --lh-dark-green: #16a085;
    --lh-purple: #8e44ad;
    --lh-orange: #e67e22;
    --lh-yellow: #f1c40f;

    --lh-paper-bg: 255, 251, 240;
    --lh-string-color: 192, 57, 43;
    --lh-book-color: var(--gray-monochrome);
    --lh-tape-color: 90,90,90,0.3;
    --lh-white-bg: 249,249,249;
    --lh-dark-bg: 50, 50, 50;
    --lh-highlighter: var(--bright-accent);
    --lh-border-color: var(--gray-monochrome);
    --lh-wiki-note-color: var(--bright-accent)
}

/**
 *  旧代码合集
 *  为了向下兼容而保留
 */

.grid-container{display:flex;flex-direction:row;flex-wrap:wrap;width:100%}.grid-container,.grid-container [class*=grid]{box-sizing:border-box}[class*=grid]{padding:5px}.grid{width:100%}.grid-large{width:75%}.grid-big{width:50%}.grid-medium{width:33.33%}.grid-small{width:25%}@media screen and (min-width:768px){.wd-grid-large{width:75%}.wd-grid,.wd-grid-big{width:50%}.wd-grid-medium{width:33.33%}.wd-grid-small{width:25%}}.text-hover-hide{opacity:0;transition:opacity .3s}.text-hover-hide:hover{opacity:1}.text-block-hide{background:rgb(var(--black-monochrome));color:rgb(var(--black-monochrome));transition:background .3s}.text-block-hide:hover{background:0 0}.text-blur-hide,.text-blur-hover-hide{filter:blur(.3rem);-webkit-filter:blur(.3rem) transition: blur .3s}.text-blur-hover-hide:hover{filter:blur(0);-webkit-filter:blur(0)}.lyric-box{text-align:center;font-size:1.05rem;display:flex;flex-direction:column;flex-wrap:wrap;justify-content:center}.lyric-box p{margin:1.5em auto}.lyric-box.with-bigger-line p{margin:3em auto}

/**
 *  便签纸
 *  notepaper
 */

.notepaper {
    background: linear-gradient(rgb(var(--lh-paper-bg)) 95%, #ddd 0);
    line-height: 2em;
    background-size: 100% 2em;
    background-attachment: local;
    border: 2em solid rgb(var(--lh-paper-bg));
    box-shadow: 0 0.1rem 0.3rem rgba(0,0,0,0.2);
    padding: 0;
    margin: 1em auto;
    box-sizing: border-box;
    position: relative
}
.notepaper p {
    margin: 0;
    font-size: 1.05rem;
    letter-spacing: 0.1rem;
    line-height: inherit
}
.notepaper.narrow,
.notepaper.wide {
        width: 90%
}
@media screen and (min-width:768px){
    .notepaper.narrow {
        width: 50%
    }
    .notepaper.wide {
        width: 75%
    }
}

.notepaper.tight {
    border-width: 1rem;
    border-left-width: 1.2rem;
    border-right-width: 1.2rem;
    line-height: 1.8em;
    background-size: 100% 1.8em;
    font-size: 13px
}

.notepaper.with-string::before {
    content: '';
    width: 0.5em;
    height: 6rem;
    background: rgb(var(--lh-string-color));
    top: -2rem; right: -1rem;
    display: block;
    position: absolute;
    box-shadow: 0 0.1em 0.2em rgba(0,0,0,0.2);
    clip-path: polygon(-100% -100%,100% 0%,100% 100%,50% 98%,0% 100%);
}
.notepaper.with-tape::before {
    content: '';
    border: 1px solid #ddd;
    background: rgba(var(--lh-tape-color));
    width: 1.5em;
    height: 4em;
    transform: rotate(45deg);
    display: block;
    position: absolute;
    top: -3em;
    left: -1.8em
}

.notepaper.tight.with-string::before {
    top: -1rem;
    right: -0.25rem;
}
.notepaper.tight.with-tape::before {
    top: -2.5em;
    left: -1.3em
}

.notepaper.page {
    min-height: 36em;
    counter-increment: page;
    display: flex;
    flex-direction: column;
    justify-content: space-between
}
@media screen and (min-width:768px){
    .notepaper.page {
        width: 70%
    }
}
.notepaper.page:after {
    content: counter(page);
    display: block;
    text-align: center
}
.notepaper-group {
    counter-reset: page;
}

.book-pattern {
    display: flex;
    flex-wrap: wrap;
    flex-direction: row
}
.book-pattern .notepaper.page:not(.notepaper > .notepaper) {
    width: 100%
}
@media screen and (min-width: 768px) {
    .book-pattern .notepaper.page:not(.notepaper > .notepaper) {
        width: 50%
    }
}

.book-wrapper {
    background: rgb(var(--lh-book-color));
    padding: 0.5rem;
    box-shadow: 0 0.1rem 0.2rem rgba(0,0,0,0.2);
    border-radius: 5px;
    margin: 1rem auto
}
@media screen and (min-width: 768px) {
    .book-wrapper .notepaper {
        margin: 0
    }
}

/**
 *  文字修饰
 */

.text-highlighted {
    position: relative
}
.text-highlighted::before {
    content: "";
    position: absolute;
    height: 0.9em;
    bottom: 2px;
    left: -2px;
    width: 105%;
    z-index: -1;
    background-color: rgb(var(--lh-highlighter));
    opacity: .6;
    transform: skew(-15deg);
    transition: opacity .2s ease;
    border-radius: 3px 8px 10px 6px;
    transition: 0.1s ease background-color;
}

.text-underlined {
    text-decoration: underline;
    text-underline-offset: 4px;
    text-decoration-thickness: 2px;
    text-decoration-color: rgb(var(--lh-highlighter))
}
.text-wavy {
    text-decoration: underline wavy;
    text-underline-offset: 4px;
    text-decoration-color: rgb(var(--lh-highlighter))
}

.text-circled,
.text-squared {
    display: inline-block;
    border: 2px solid rgb(var(--lh-highlighter));
    border-radius: 100%;
    box-sizing: border-box
}
.text-squared { border-radius: 0 }

.text-shadow { text-shadow: 0.075em 0.075em 0 rgb(var(--lh-highlighter)) }

.text-highlighted.td-red::before { background: var(--lh-red) }
.text-circled.td-red, .text-squared.td-red { border-color: var(--lh-red) }
.text-underlined.td-red, .text-wavy.td-red { text-decoration-color: var(--lh-red) }

.text-highlighted.td-blue::before { background: var(--lh-blue) }
.text-circled.td-blue, .text-squared.td-blue { border-color: var(--lh-blue) }
.text-underlined.td-blue, .text-wavy.td-blue { text-decoration-color: var(--lh-blue) }

.text-highlighted.td-green::before { background: var(--lh-green) }
.text-circled.td-green, .text-squared.td-green { border-color: var(--lh-green) }
.text-underlined.td-green, .text-wavy.td-green { text-decoration-color: var(--lh-green) }

.text-highlighted.td-darkgreen::before { background: var(--lh-dark-green) }
.text-circled.td-darkgreen, .text-squared.td-darkgreen { border-color: var(--lh-dark-green) }
.text-underlined.td-darkgreen, .text-wavy.td-darkgreen { text-decoration-color: var(--lh-dark-green) }

.text-highlighted.td-purple::before { background: var(--lh-purple) }
.text-circled.td-purple, .text-squared.td-purple { border-color: var(--lh-purple) }
.text-underlined.td-purple, .text-wavy.td-purple { text-decoration-color: var(--lh-purple) }

.text-highlighted.td-yellow::before { background: var(--lh-yellow) }
.text-circled.td-yellow, .text-squared.td-yellow { border-color: var(--lh-yellow) }
.text-underlined.td-yellow, .text-wavy.td-yellow { text-decoration-color: var(--lh-yellow) }

.text-highlighted.td-orange::before { background: var(--lh-orange) }
.text-circled.td-orange, .text-squared.td-orange { border-color: var(--lh-orange) }
.text-underlined.td-orange, .text-wavy.td-orange { text-decoration-color: var(--lh-orange) }

/* 隐藏文字 */

.text-blank { color: rgba(0,0,0,0) }
.text-block {
    background: rgb(var(--black-monochrome));
    color: rgb(var(--black-monochrome));
}
.text-blur {
    filter: blur(0.3em);
    -webkit-filter: blur(0.3em)
}

.text-hoverback,
.text-selectback {
    transition-duration: 0.3s;
    transition-property: background, transform, color
}

.text-blank.text-hoverback:hover,
.text-blank.text-selectback::selection,
.text-blank.text-selectback *::selection { color: rgb(var(--black-monochrome)) }

.text-block.text-hoverback:hover { background: transparent!important }
.text-block.text-selectback::selection,
.text-block.text-selectback *::selection { color: rgb(var(--white-monochrome, 255, 255, 255)) }

.text-blur.text-hoverback:hover { filter: blur(0)!important; -webkit-filter: blur(0)!important }

/**
 * 附加项
 */
.with-border, .with-box-style { border: 1px solid rgb(var(--bright-accent)) }
.with-border-dark { border: 1px solid rgb(var(--black-monochrome)) }
.with-border-light { border: 1px solid rgb(var(--white-monochrome)) }
.with-border-thick { border-width: 2px }

.with-shadow-sm { box-shadow: 0 0 0.1em rgba(0,0,0,0.2) }
.with-shadow { box-shadow: 0 0.1em 0.2em rgba(0,0,0,0.2) }
.with-shadow-lg { box-shadow: 0 0.15em 0.3em rgba(0,0,0,0.2) }
.with-shadow-xl { box-shadow: 0 0.2em 0.5em rgba(0,0,0,0.2) }
.with-shadow-xxl { box-shadow: 0 0.25em 0.8em rgba(0,0,0,0.2) }

.with-padding, .with-box-style { padding: 0.25em 1em }
.with-p-sm { padding: 0.125em 0.5em }
.with-p-lg { padding: 0.5em 2em }

.with-margin, .with-box-style { margin: 1em auto }
.with-m-sm { margin: 0.5em auto }
.with-m-lg { margin: 2em auto }

.with-narrow-width {
    width: 90%!important;
    margin-left: auto;
    margin-right: auto
}
@media screen and (min-width: 768px) {
    .with-narrow-width { width: 75%!important }
}
[class*="with-bg-"], [class*="with-bg-"] h1 { color: #fff!important }
.with-bg-red { background: var(--lh-red)!important }
.with-bg-blue { background: var(--lh-blue)!important }
.with-bg-green { background: var(--lh-green)!important }
.with-bg-darkgreen { background: var(--lh-dark-green)!important }
.with-bg-yellow { background: var(--lh-yellow)!important }
.with-bg-orange { background: var(--lh-orange)!important }
.with-bg-purple { background: var(--lh-purple)!important }

/**
 * 删除类
 */

.offwith-shadow { box-shadow: none!important }
.offwith-border { border: none!important }
.offwith-padding, .offwith-pam { padding: 0!important }
.offwith-margin, .offwith-pam { margin: 0!important }

.offwith-width-limit {
    width: auto!important;
    margin-left: auto!important;
    margin-right: auto!important
}

div[class*="grider"].offwith-grid-gap { grid-gap: 0!important }

/**
 * 网格布局
 */

/* Gridder 容器 */

div[class*="gridder"] {
    display: grid;
    box-sizing: border-box;
    grid-gap: 1rem;
    padding: 0
}
div[class*="gridder"] * { box-sizing: border-box }

.gridder, .gridder-col-2 {
    grid-template-columns: 1fr 1fr;
}
.gridder-col-3 {
    grid-template-columns: repeat(3, 1fr);
}
.gridder-col-4 {
    grid-template-columns: repeat(4, 1fr);
}

@media screen and (min-width: 768px) {
    .pc-gridder, .pc-gridder-col-2 {
       grid-template-columns: 1fr 1fr;
   }
   .pc-gridder-col-3 {
       grid-template-columns: repeat(3, 1fr);
   }
   .pc-gridder-col-4 {
       grid-template-columns: repeat(4, 1fr);
   }
}

.spanner, .spanner-2 {
    grid-column-start: span 2;
}
.spanner-3 {
    grid-column-start: span 3;
}

/**
 * 告示组件
 */
.signblock,
.signblock-dark,
.signblock-warn {
    margin: 1rem auto;
    box-shadow: 0 0.1rem 0.3rem rgba(0,0,0,0.4);
    background: rgb(var(--lh-white-bg));
    font-size: 1.05rem;
    padding: 2rem
}
@media screen and (min-width: 768px) {
    .signblock,
    .signblock-dark,
    .signblock-warn {
        width: 75%
    }
}
.signblock-dark,
.signblock-dark h1 {
    background: rgb(var(--lh-dark-bg));
    color: #fff
}
.signblock-warn,
.signblock-warn h1 {
    background: var(--lh-red);
    color: #fff
}

.signblock h1,
.signblock-dark h1,
.signblock-warn h1 {
    text-align: center;
    font-size: 2rem;
    margin: 0;
    font-weight: 700
}
.signblock-img {
    display: flex;
    flex-direction: row;
    justify-content: center
}
.signblock-img img {
    width: 8em
}
.signblock-footer {
    font-size: 0.9em;
    text-align: center;
    margin: 0.5rem 0;
    font-weight: bolder;
    display: block
}

/**
 * 报告
 */

.reportblock,
.reportblock-dark {
    border: 2px solid rgb(var(--lh-border-color));
    box-shadow: 0 0.1rem 0.2rem rgba(0,0,0,0.3);
    background: rgb(var(--white-monochrome));
    padding: 0.8rem 1.5rem;
    padding-bottom: 0.4rem;
    margin: 1.5rem auto;
    margin-bottom: 1rem;
    position: relative
}

.reportblock hr,
.reportblock-dark hr {
    background-color: rgb(var(--lh-border-color));
    margin-left: -1.5rem;
    margin-right: -1.5rem
}

.reportblock h1:first-child,
.reportblock-dark h1:first-child {
    position: absolute;
    top: -1rem;
    left: 1.5rem;
    font-size: 110%;
    font-weight: 600;
    background: rgb(var(--lh-border-color));
    color: #fff;
    padding: 0.2rem 0.5rem;
    margin: 0;
}

.reportblock-dark,
.reportblock-dark h1 {
    border-color: rgb(var(--lh-white-bg));
    background: rgb(var(--lh-dark-bg));
    color: #fff
}

.reportblock-dark hr {
    background-color: rgb(var(--lh-white-bg));
}

/* 更好的折叠框 */

.bettercollap {
  margin: 1em 0;
}

.bettercollap .collapsible-block {
  width: auto;
  overflow: hidden;
  border: 1px solid rgb(var(--lh-border-color))
}

.bettercollap .collapsible-block-content,
.bettercollap .collapsible-block-link {
  background: rgb(var(--white-monochrome));
  padding: 0.5em
}

.bettercollap .collapsible-block-content {
  padding-left: 1em;
  padding-right: 1em
}

.bettercollap .collapsible-block-link {
  color: rgb(var(--lh-border-color));
  background: rgb(var(--white-monochrome));
  transition: .3s;
  display: block;
}
.bettercollap .collapsible-block-link:hover,
.bettercollap .collapsible-block-unfolded .collapsible-block-link,
.styledcollap.bettercollap .collapsible-block-link {
  color: rgb(var(--white-monochrome));
  background: rgb(var(--lh-border-color))!important;
  text-decoration: none
}

.bettercollap .collapsible-block-link:hover a { color: rgb(var(--white-monochrome)) }

.bettercollap .collapsible-block-link::before {
  content: "\25BC";
  display: inline-block;
  margin-right: 0.5em;
  transform: rotate(-90deg) scale(0.9)
}
.bettercollap .collapsible-block-unfolded .collapsible-block-link::before {
   transform: rotate(0) scale(0.9)
}

.bettercollap .collapsible-block + .collapsible-block { border-top: none }

.styledcollap.bettercollap .collapsible-block {
  border-radius: 2px;
  box-shadow: 0 0.1rem 0.2rem rgba(0,0,0,0.3)
}

.styledcollap.bettercollap .collapsible-block-content {
  background-color: rgb(var(--pale-gray-monochrome));
  border-width: 3px
}

.styledcollap.bettercollap .collapsible-block-link:hover {
  background: rgba(var(--lh-border-color),0.95)!important;
}

/**
 * 提示框
 */

.infoblock {
    color: #f1f1f1;
    font-weight: bold;
    background: #424242;
    padding: 5px 5px 5px 5px;
    border-radius: 4px;
    margin: -0.5rem 0 1rem 0;
    display: block;
    width: fit-content;
    padding-right: 25px;
}

.infoblock::before {
    content: "ⓘ "
}

/**
 * 单页迭代
 */

.offset-page:not(:target), .offset-page:target ~ div#u-default-page { display: none }
.offset-page:target { display: block }
```

<details>
<summary>+ Show code</summary>

```
:root {
                  --theme-base: "Black Highlighter";
                  --theme-id: "highlighter-bhl";
                  --theme-name: "Highlighter";

                  --logo-image: url("http://backrooms-wiki.wdfiles.com/local--files/component%3Atheme/pridelogo.png");
                  --header-title: "The Backrooms";
                  --header-subtitle: "You've been here before.";

                  --white-monochrome: 252, 252, 252;
                  --pale-gray-monochrome: var(--white-monochrome);
                  --light-pale-gray-monochrome: var(--bright-accent);
                  --very-light-gray-monochrome: var(--bright-accent);
                  --light-gray-monochrome: var(--bright-accent);
                  --gray-monochrome: var(--bright-accent);
                  --dark-gray-monochrome: var(--white-monochrome);
                  --black-monochrome: 12, 12, 12;
                  --pale-accent: var(--bright-accent);
                  --bright-accent: 255, 88, 88;
                  --medium-accent: var(--bright-accent);
                  --dark-accent: var(--bright-accent);
                  --alt-accent: 242, 122, 8;

                  --swatch-text-dark: var(--black-monochrome);
                  --swatch-text-light: var(--black-monochrome);
                  --swatch-important-text: var(--bright-accent);

                  --swatch-headerh1-color: var(--black-monochrome);
                  --swatch-headerh2-color: var(--black-monochrome);
                  --swatch-topmenu-border-color: var(--bright-accent);
                  --swatch-topmenu-bg-color: var(--white-monochrome);
                  --swatch-menutxt-light-color: var(--black-monochrome);

                  --rating-module-button-color: var(--black-monochrome);
                  --rating-module-button-plus-color: var(--bright-accent);
                  --rating-module-button-negative-color: var(--bright-accent);
                  --rating-module-button-cancel-color: var(--bright-accent);
                  --rating-module-button-credit-color: var(--bright-accent);
                  --rating-module-text-color: var(--black-monochrome);
                  --rating-module-text-hover-color: var(--black-monochrome);

                  --toggle-roundness: 0.2rem;

                  --gradient-header: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100' viewBox='0 0 100 100'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23bbbbbb' fill-opacity='0.4'%3E%3Cpath opacity='.5' d='M96 95h4v1h-4v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9zm-1 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9z'/%3E%3Cpath d='M6 5V0H5v5H0v1h5v94h1V6h94V5H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E"), linear-gradient(#fcfcfc,#fcfcfc);
                  --gradient-topmenu-mobile: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100' viewBox='0 0 100 100'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23bbbbbb' fill-opacity='0.4'%3E%3Cpath opacity='.5' d='M96 95h4v1h-4v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9zm-1 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9z'/%3E%3Cpath d='M6 5V0H5v5H0v1h5v94h1V6h94V5H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E"), linear-gradient(#fcfcfc,#fcfcfc);
                  --diagonal-stripes: linear-gradient(transparent 0);

    --lh-paper-bg: var(--white-monochrome);
    --lh-book-color: var(--black-monochrome);
    --lh-tape-color: var(--black-monochrome),0.1;
    --lh-white-bg: var(--white-monochrome);
    --lh-dark-bg: var(--black-monochrome);

    --fnColor: rgb(var(--bright-accent));
}

::selection {
    background-color: rgb(var(--bright-accent));
}

::-moz-selection {
    background-color: rgb(var(--bright-accent));
}

#page-title {
  animation: fadeIn 2s;
}

#header {
  background-position: 0 2rem;
  background-size: auto 4rem;
  animation: logo 2.5s;
}

#header h1 a:before,#top-bar {
  animation: header 3s;
}

#header h2, #header h2 span, #header h2 span::before {
  animation: header2 3.5s;
}

#header h1 a:before,#header h2 span::before {
  background: rgba(var(--bright-accent),1);
}

  @keyframes fadeIn {
  0% {clip-path: polygon(0% 0%,0% 0%, -10% 100%,0% 100%);}
  100% {clip-path: polygon(0% 0%,110% 0%, 100% 100%,0% 100%);}
  }

@keyframes logo {
  0% {background-position: -6rem 2rem;}
  75% {background-position: -6rem 2rem;}
  100% {background-position: 0 2rem;}
}

@keyframes header {
  0% {clip-path: polygon(0% 0%,0% 0%, -10% 100%,0% 100%);}
  75% {clip-path: polygon(0% 0%,0% 0%, -10% 100%,0% 100%);}
  100% {clip-path: polygon(0% 0%,110% 0%, 100% 100%,0% 100%);}
}

@keyframes header2 {
  0% {clip-path: polygon(0% 0%,0% 0%, -10% 100%,0% 100%);}
  75% {clip-path: polygon(0% 0%,0% 0%, -10% 100%,0% 100%);}
  100% {clip-path: polygon(0% 0%,110% 0%, 100% 100%,0% 100%);}
}

div#extra-div-1 {
    content: "";
    position: fixed;
    top:0;
    left: 0;
    width:100vw;
    height:100vh;
    background-color: #fcfcfc;
background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100' viewBox='0 0 100 100'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23bbbbbb' fill-opacity='0.4'%3E%3Cpath opacity='.5' d='M96 95h4v1h-4v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9zm-1 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9z'/%3E%3Cpath d='M6 5V0H5v5H0v1h5v94h1V6h94V5H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    background-repeat: repeat;
    opacity: 1;
    z-index: -1;
    background-attachment: fixed;
}

    #top-bar {
    --dropdown-border-color: var(--bright-accent), 0.5;
}

    #side-bar,
    #side-bar:hover {
    background-color: #fcfcfc;
background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100' viewBox='0 0 100 100'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23bbbbbb' fill-opacity='0.4'%3E%3Cpath opacity='.5' d='M96 95h4v1h-4v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9zm-1 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9z'/%3E%3Cpath d='M6 5V0H5v5H0v1h5v94h1V6h94V5H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    background-repeat: repeat;
    padding-left: 0;
    }

 #page-content ul {
        list-style-image: url('data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiIHN0YW5kYWxvbmU9Im5vIiA/Pgo8IURPQ1RZUEUgc3ZnIFBVQkxJQyAiLS8vVzNDLy9EVEQgU1ZHIDEuMS8vRU4iICJodHRwOi8vd3d3LnczLm9yZy9HcmFwaGljcy9TVkcvMS4xL0RURC9zdmcxMS5kdGQiPgo8c3ZnIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgeG1sbnM6eGxpbms9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGxpbmsiIHZlcnNpb249IjEuMSIgd2lkdGg9IjFyZW0iIGhlaWdodD0iMXJlbSIgdmlld0JveD0iMCAwIDM1IDM1IiB4bWw6c3BhY2U9InByZXNlcnZlIj4KPGRlc2M+Q3JlYXRlZCB3aXRoIEZhYnJpYy5qcyA0LjYuMDwvZGVzYz4KPGRlZnM+CjwvZGVmcz4KPGcgdHJhbnNmb3JtPSJtYXRyaXgoMSAwIDAgMSAxNy41IDE3Ljc1KSIgaWQ9IlZ5YlMtT3lmWS1tWVRQX3ZwaTVWcSIgID4KPHBhdGggc3R5bGU9InN0cm9rZTogcmdiKDAsMCwwKTsgc3Ryb2tlLXdpZHRoOiAwOyBzdHJva2UtZGFzaGFycmF5OiBub25lOyBzdHJva2UtbGluZWNhcDogYnV0dDsgc3Ryb2tlLWRhc2hvZmZzZXQ6IDA7IHN0cm9rZS1saW5lam9pbjogbWl0ZXI7IHN0cm9rZS1taXRlcmxpbWl0OiA0OyBmaWxsOnJnYih2YXIoLS1icmlnaHQtYWNjZW50KSkgcmdiKDI1Miw4OCw4OCk7IGZpbGwtcnVsZTogbm9uemVybzsgb3BhY2l0eTogMC42OyIgdmVjdG9yLWVmZmVjdD0ibm9uLXNjYWxpbmctc3Ryb2tlIiAgdHJhbnNmb3JtPSIgdHJhbnNsYXRlKDAsIDApIiBkPSJNIC02LjQ3NDM1IC0xMS4wODcxNCBDIC0xMS4wOTkzNTAwMDAwMDAwMDEgLTkuNTAzODEgLTE4LjcyNDM1IDAuMjQ2MTkwMDAwMDAwMDAwMzUgLTE1LjE4MjY4MDAwMDAwMDAwMSA0Ljk1NDUzIEMgLTExLjY0MTAxMDAwMDAwMDAwMSA5LjY2Mjg2IC0wLjE4MjY4MDAwMDAwMDAwMTI5IDE2LjkxMjg2MDAwMDAwMDAwMiAyLjE5MjMxOTk5OTk5OTk5ODcgMTEuODI5NTMgQyA0LjU2NzMxOTk5OTk5OTk5OSA2Ljc0NjIgMjEuNDAwNjUgLTAuMDAzODAwMDAwMDAwMDAwMDI1NiAxNC40MDA2NDk5OTk5OTk5OTkgLTguNDYyMTQgQyA3LjQwMDY0OTk5OTk5OTk5OSAtMTYuOTIwNDcgLTEuODQ5MzUwMDAwMDAwMDAxMiAtMTIuNjcwNDcgLTYuNDc0MzUwMDAwMDAwMDAxIC0xMS4wODcxNCB6IiBzdHJva2UtbGluZWNhcD0icm91bmQiIC8+CjwvZz4KPC9zdmc+');
    }

 #page-content a:not([href*="javascript:;"]) {
        color: rgba(var(--swatch-primary), 1);
        -webkit-box-decoration-break: clone;
        box-decoration-break: clone;
        box-shadow: inset 0 0 0 0 rgba(var(--swatch-primary), 1);
        transition:
            box-shadow 0.3s cubic-bezier(0.4, 0.0, 0.2, 1),
            color 300ms cubic-bezier(0.4, 0.0, 0.2, 1);
        border-radius:10px 8px 12px 6px;
    }

    #page-content a:not([href*="javascript:;"]):hover {
        box-shadow: inset 45rem 0 0 0 rgba(var(--swatch-primary), 1);
        text-decoration: none;
        color: rgb(var(--black-monochrome))
    }

 .collapsible-block a {
        color: rgba(var(--swatch-primary), 1);
        -webkit-box-decoration-break: clone;
        box-decoration-break: clone;
        box-shadow: inset 0 0 0 0 rgba(var(--swatch-primary), 1);
        transition:
            box-shadow 0.3s cubic-bezier(0.4, 0.0, 0.2, 1),
            color 300ms cubic-bezier(0.4, 0.0, 0.2, 1);
        border-radius:10px 8px 12px 6px;
    }

    .collapsible-block a:hover {
        box-shadow: inset 45rem 0 0 0 rgba(var(--swatch-primary), 1);
        text-decoration: none;
        color: rgb(var(--black-monochrome))
    }

 #page-content a:visited {
        color: rgba(120,120,120);
        -webkit-box-decoration-break: clone;
        box-decoration-break: clone;
        box-shadow: inset 0 0 0 0 rgba(var(--black-monochrome));
        transition:
            box-shadow 0.3s cubic-bezier(0.4, 0.0, 0.2, 1),
            color 300ms cubic-bezier(0.4, 0.0, 0.2, 1);
        border-radius:10px 8px 12px 6px;
    }

    #page-content a:visited:hover {
        box-shadow: inset 45rem 0 0 0 rgb(var(--black-monochrome));
        text-decoration: none;
        color: rgb(var(--black-monochrome));
    }

 #page-content a.newpage {
        color: rgba(var(--alt-accent), 1);
        -webkit-box-decoration-break: clone;
        box-decoration-break: clone;
        box-shadow: inset 0 0 0 0 rgb(var(--alt-accent));
        transition:
            box-shadow 0.3s cubic-bezier(0.4, 0.0, 0.2, 1),
            color 300ms cubic-bezier(0.4, 0.0, 0.2, 1);
        border-radius:10px 8px 12px 6px;
    }

    #page-content a.newpage:hover {
        box-shadow: inset 45rem 0 0 0 rgb(var(--alt-accent));
        text-decoration: none;
        color: rgb(var(--black-monochrome));
    }

    .yui-navset .yui-nav li a::before {
        --clip-path:
            polygon(0 0,
                -0.25rem 0,
                -1rem 100%,
                0 100%);
    }

    .yui-navset .yui-nav li:hover a::before,
    .yui-navset .yui-nav li:active a::before,
    .yui-navset .yui-nav li:focus a::before {
        --clip-path:
            polygon(0 0,
                calc(100% + 1rem) 0,
                calc(100% + 0.75rem) 100%,
                0 100%);
    }

.yui-navset .yui-nav li.selected {
    transform: unset;
}

tbody {
    background-color: rgba(var(--white-monochrome),.05);
}

table.wiki-content-table {
    border-spacing: 0;
    overflow: auto;
    min-width: 100%
}
#main-content table.wiki-content-table th {
    color: rgba(var(--black-monochrome));
    background: rgba(var(--bright-accent),.6);
}
#main-content table.wiki-content-table td, table.wiki-content-table th {
    padding: 6px 13px
}
table.wiki-content-table tr {
    background-color: rgba(var(--white-monochrome),.05);
}
table.wiki-content-table tr:nth-child(odd) {
    background-color: rgba(var(--bright-accent),.05);
}

#page-content table.wiki-content-table th, #page-content table.wiki-content-table td, #page-content div.b-tables table.wiki-content-table th, #page-content div.b-tables table.wiki-content-table td {
    border: 0.15rem solid rgba(var(--tables-border),.6) !important;
}

#page-content hr{
display:grid;
margin: .5rem;
height:15px;
background:rgb(var(--bright-accent));
opacity:0.6;
border:none;
transform:skew(-15deg);
border-radius:3px 8px 10px 6px;
}

code,.code{
    background:rgba(var(--pale-gray-monochrome),.6);
}

.styled-quote {
    background-color: rgba(var(--gray-monochrome),.15);
    border-left: 0.5rem solid rgba(var(--gray-monochrome));
    padding: 0.1rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
}

.dark-styled-quote {
    background-color: rgba(var(--gray-monochrome),.6);
    border-left: 0.5rem solid rgba(var(--gray-monochrome));
    padding: 0.1rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
}

.lightblock {
    background-color: rgba(var(--gray-monochrome),.15);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
}

.darkblock {
    background-color: rgba(var(--gray-monochrome),.6);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
}

.dark-styled-quote a, .darkblock a{
    background-color: rgba(var(--white-monochrome),.6);
    border-radius:10px 8px 12px 6px;
    padding: 2px 0.6rem;
}

#page-content .dark-styled-quote hr, #page-content  .darkblock hr{
    background-color: rgba(var(--white-monochrome));
}

.marked{
        border-radius:90px 20px 120px 40px;
}

.clipped {
    padding-right:3.2rem;
    clip-path: polygon(-100% -100%,100% 0%,calc(100% - 3rem) 50%,100% 100%,0% 100%);
}

.clipblock{
    background-color: rgba(var(--white-monochrome));
    margin: 0.5rem 0.25rem;
    padding: 0.01rem 3.2rem 0.01rem 1rem;
    clip-path: polygon(-100% -100%,100% 0%,calc(100% - 3rem) 50%,100% 100%,0% 100%);
    border: 0.3rem solid rgba(var(--gray-monochrome));
}

.holeblock {
    background-color: #fcfcfc;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100' viewBox='0 0 100 100'%3E%3Cg fill-rule='evenodd'%3E%3Cg fill='%23bbbbbb' fill-opacity='0.4'%3E%3Cpath opacity='.5' d='M96 95h4v1h-4v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4h-9v4h-1v-4H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15v-9H0v-1h15V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h9V0h1v15h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9h4v1h-4v9zm-1 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm9-10v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-10 0v-9h-9v9h9zm-9-10h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9zm10 0h9v-9h-9v9z'/%3E%3Cpath d='M6 5V0H5v5H0v1h5v94h1V6h94V5H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    background-repeat: repeat;
    background-attachment: fixed;
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0rem 0rem 0.6rem 0 inset rgba(var(--black-monochrome),.6);
}

.glassblock {
    background-color: rgba(var(--white-monochrome),.2);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0.1rem 0.1rem 0.2rem 0 rgba(var(--black-monochrome),.6),inset 0rem 0rem 0.2rem 0 rgba(var(--black-monochrome),.6);
    border: 0.15rem solid rgba(var(--black-monochrome));
    border-radius: 0.3rem;
    backdrop-filter: blur(1px);
}

div.wiki-note {
    background-color: rgb(var(--bright-accent));
}

#toc #toc-list a:hover{
        color: rgb(var(--black-monochrome));
}

#page-content .top-box:before {
    display: none;
}

#page-content .top-box {
    background: rgba(var(--bright-accent),.2);
    border: 0.1rem solid rgb(var(--bright-accent));
    color: rgb(var(--black-monochrome));
}

#page-content .top-box .gradient-box {
    background: unset;
    padding: 0.5rem;
}

#page-content .header-diamond {
    background: unset;
}

#page-content .header-diamond .diamond-pattern {
    background: unset;
}

#page-content .header-diamond .diamond-color {
    mask: unset;
    -webkit-mask: unset;
    background: rgba(var(--bright-accent),.2);
    border: 0.1rem solid rgb(var(--bright-accent));
}

#page-content .header-diamond .bg {
    mask: unset;
    -webkit-mask: unset;
    background: transparent;
}

#page-content .header-diamond .diamond-image {
    background: rgb(var(--black-monochrome));
}

#page-content .header-diamond:after {
    display: none;
}

#page-content .bottom-box ul li {
    color: rgb(var(--black-monochrome));
}

#odialog-container div.owindow {
    border: 0.2rem solid rgba(var(--swatch-alternate-color), 0.25);
    box-shadow: none;
}

.footnotes-footer, .bibitems{
    background-color: rgba(var(--white-monochrome),.2);
}

.footnotes-footer .title, .bibitems .title{
    border-radius:10px 8px 12px 6px;
}

#license-area a:hover{
    color: rgb(var(--black-monochrome));
}

#license-area a::before{
    background-color: rgba(var(--bright-accent),.2);
}

.fncon {
    background: rgba(var(--bright-accent),.15);
    border:none;
    border-left: 0.5rem solid rgb(var(--bright-accent));
    padding-right: 2rem;
    clip-path: polygon(-100% -100%,100% 0%,95% 50%,100% 100%,0% 100%);
    backdrop-filter: blur(2px);
}

.with-string::before{
    clip-path: polygon(-100% -100%,100% 0%,100% 100%,50% 98%,0% 100%);
}

.thread-container .post .long .content .image:not(.collapsible-block .image) {
    object-fit: cover;
    max-height: 2em;
    width: 100%;
    transition: max-height 0.5s;
}

.thread-container .post .long .content .image:hover:not(.collapsible-block .image) {
    max-height: 100em;
}

div.scpnet-interwiki-wrapper {
    margin: 0;
    width: auto;
}

@media (min-width:768px) {

    div.scpnet-interwiki-wrapper,
    iframe.scpnet-interwiki-frame {
        width: 100%;
    }
}

/* Content Warning */
#page-content div#u-adult-warning {
    width: fit-content;
    margin: 0 auto 1.25rem;
    padding: 0.5rem 1rem;
    border: 3px solid #333;
    background: #e4e4e4;
    color: #333;
    text-align: center;
    font-weight: bold;
}

#page-content div#u-adult-warning>div#u-adult-header {
    font-size: 300%;
    text-shadow: 1px 2px 3px rgba(0, 0, 0, .5);
    color: #901;
}

#page-content div#u-adult-warning>div#u-adult-header p {
    margin: 0;
}

#page-content div#u-adult-warning>.error-block {
    color: unset;
    padding: unset;
    margin: unset;
    border: unset;
    margin-bottom: 1em;
}

/* Remove the white border of the user info php */
#odialog-container .owindow>div.modal-body>img[style*="padding: 2px 8px;"]:first-child {
    background-color: initial !important;
}

/* SHORT DESCRIPTION OF CHANGES */
form#edit-page-form .edit-page-bottomtable tr>td:nth-of-type(1)>div:nth-of-type(1)::before {
    content: "SHORT DESCRIPTION OF CHANGES:";
}

table.page-history tr:nth-of-type(2) td:nth-of-type(1)::before {
    content: "REV.";
}

table.page-history tr:nth-of-type(2) td:nth-of-type(3)::before {
    content: "FLAGS";
}

table.page-history tr:nth-of-type(2) td:nth-of-type(4)::before {
    content: "ACTIONS";
}

table.page-history tr:nth-of-type(2) td:nth-of-type(5)::before {
    content: "BY";
}

table.page-history tr:nth-of-type(2) td:nth-of-type(6)::before {
    content: "DATE";
}

#site-tools-box::before {
    content: "Site tools";
}

#main-content .page-tags::before {
    content: "Tags\0021b4";
}

#login-status #account-options li>a[href*="/messages"]::after {
    content: "Messages";
}

[id*="u-credit"] div.credit-back::before {
    content: "Back";
}

#toc #toc-action-bar a::after {
    content: "Content";
}

/* Sidebar logo adaption */
#side-bar .side-block.media a[href*="discord"] {
    --social-logo-mask: var(--discord-mask-round);
}

#side-bar .side-block.media a[href*="b23.tv"] {
    --social-logo-mask: var(--bilibili-mask-round);
    --social-color: var(--bilibili-icon-color);
}

#side-bar .side-block.media a[href*="fandom"] {
    --social-logo-mask: var(--fandom-mask-round);
    --social-color: var(--fandom-icon-color);
}

#side-bar .side-block.media a[href*="tieba"] {
    --social-logo-mask: var(--tieba-mask-round);
    --social-color: var(--tieba-icon-color);
}
```

</details>

⚠️ Content Warnings ⤴

> [!danger] Survival Difficulty
> **Survival Difficulty**

**Level 168** is the 169th level of the Backrooms.

## **Description**

**Level 168** resembles a lush, grassy mountainous crater with a subalpine oceanic climate. The level stretches approximately two (2) miles in diameter, with an area of a little over three (3) square miles. The central field is surrounded by a circular ring of snowy peaks at a height of nearly two (2) miles. The terrain remains mostly constant throughout the base of the level, with plentiful living space, vegetation, and water supply.

![[media/level-168/168pba-medium.jpg|A large forested plain surrounded by snowcapped mountains. A small village resides in the center.]]

*A photo taken of Level 168 upon initial discovery.*

At the center of the crater is a small village, housing precisely two hundred sixty-three (263) native constituents.[^1] (See **Bases, Outposts and Communities**) Architecture within the village varies, but commonly shows mountain chalet and Adirondack styles and patterns. Housing interiors appear to be well furnished, with the inclusion of typical household amenities and leisure items. Although most structures lack electric appliances, primitive plumbing and filtration systems dependent on the surrounding water features are present.

**Level 168** does not have a standard day-and-night cycle, instead having one night per three hundred sixty-four (364) days. The gradual shift from day to night occurs within a few hours, as conventionally experienced in other levels, leaving **Level 168** in a state of perpetual noon for most of the year. Precious materials are common in the level, with inhabitants having sizeable deposits of gold and silver. Evidence suggests that the crater is the only extant area of the level, as both human and mechanised attempts to explore beyond its confines have resulted in level relocation or, in rare cases, death.

---

## **Bases, Outposts and Communities**

#### Species 168 Colony

Species[^2] 168 is a passive colony of members physically identical to humans residing within **Level 168**. Individual Species 168 members are capable of moderate to heavy physical labor, critical thinking, and sexual reproduction. Genetic and biological differences from *Homo sapiens* are detailed in **Addendum 168-B**.

![[media/level-168/168pba1-medium.jpg|A house on the edge of a small cliff raised by wooden housing stilts.]]

*Houses on the outskirts of Species 168's central village.*

Species 168 exclusively resides in **Level 168**'s central village. Species 168 primarily uses a direct democracy, though changes to political, economic, or legal policy are rare. Members of the species are typically multilingual, with most fluent in French, English, and rarely German or other archaic European languages. Species 168 predominantly practices a form of spiritualism, with beliefs rooted in multiple early religions. Schooling among younger members of Species 168 covers basic arithmetic, lingual studies, and survival skills, with opportunities to learn further, specialized skills. Species 168's economic system is largely based on bartering, having no universal currency. Technologically, Species 168 appears to be set back a few centuries from modern devices and culture, proportional to their small societal size.

#### M.E.G. Research Base 168 - "Wishwatchers"

Led by Outpost Directors Jacob Yi (2020-21) and Jude Millet (2021-Present) and consisting of thirty-four (34) total M.E.G. personnel, Research Base 168's foremost duty is the study and analysis of **Level 168**'s geographic properties and Species 168. Research Base 168 was created in August of 2020 and has remained active since. For ethical and conservation reasons, Research Base 168 and related personnel are to be removed from the level by May 2026 May 2027 an undefined future date.

M.E.G. Research Base 168 maintains a somewhat positive relationship with Species 168.

#### B.N.T.G. Unnamed Adjacent Outpost

Holding a reciprocal relationship with Research Base 168, the outpost houses eight (8) total constituents, with the primary objective of gathering resources through direct harvesting and trading with members of Species 168. The group typically trades items found commonly throughout the Backrooms that are absent within **Level 168**, such as [[object-16|Royal Rations]], [[object-15|Firesalt]], and [[object-7|Memory Jars]].

B.N.T.G. Unnamed Adjacent Outpost maintains a very positive relationship with Species 168.

---

## **Entities**

**Level 168**'s only natural entities are Species 168. The native population has reported rare sightings of other entities; however, these claims have no substantial proof, leaving them unconfirmed.

---

## **Discovery**

**Level 168** was discovered following an unnamed member of Species 168's accidental entrance into [Level 8](https://https://backrooms-wiki.wikidot.com/level-8) and subsequent M.E.G. exploration missions to locate the level.

---

## **Entrances And Exits**

##### Entrances

**Level 168** has a single confirmed entrance point.

- Sleeping under certain trees in [[level-184|Level 184]] may result in instant transport to **Level 168**.

##### Exits

**Level 168** hosts a small number of exits, primarily into dangerous levels.

- Hiking past **Level 168**'s surrounding mountains leads to [[level-227|Level 227]].
- Certain caverns may send one to [[level-8|Level 8]].
- Noclipping during avalanches can result in entry to [[level-93|Level 93]].

---

### **Addendum 168-A: Notable Structural Landmarks in Level 168**

From off-record interviews of Species 168, **Level 168**'s central hamlet includes several important structures.

##### Town Square

Located near the northern edge of the village, the town square holds a variety of bartering and merchant stands, responsible for distributing goods. The town square also commonly acts as the central debate and decision-making center.

![[media/level-168/168pba3-medium.jpg|The outskirts of a group of village houses near a small forest.]]

*A panorama of the village's northeastern side.*

##### M.E.G. Research Base 168 Primary Outpost

RB-168 Primary Outpost, more commonly known as Outpost P, is the main data collection and analysis center for M.E.G. and B.N.T.G. operations within **Level 168**. Outpost P is primarily powered by solar energy and is situated slightly beyond the village's Northwest border. Most personnel reside throughout the village, as Outpost P does not have the resources to be fit for human occupation.

![[media/level-168/168pba2-medium.jpg|A medium-sized artificial river runs through the center with a backdrop of the sun setting behind large mountains. To the left is a small cabin.]]

*Image of Outpost P-adjacent aqueduct, taken in late 2021.*

##### Residential/Servicing Sectors

Most residential structures have been constructed on the Northern half of the village, while utilities and service buildings reside on the Southern half. Structural differences are noticeable between both sides, with higher-rise buildings to the North and shorter buildings to the South, making the sectors with clear distinctions.

<details>
<summary>+ Internal Access Only</summary>

Unauthorized access, reproduction, or circulation of this portion of Document: "Level 168" is not permitted. Failure to abide by these regulations will result in termination.

##### The Well

In the precise middle of **Level 168** (Southeast of the village's center) resides a weathered stone water well. Depth appears to be infinite or non-Euclidean, as no consistent measure has been recorded. The well's most notable anomalous effect is activated during **Level 168**'s twenty-four-hour noctournal period[^3], when an item of greatest personal value is directly dropped into the well's orifice. This ritual usually results in the granting of an individual's "wish," whether it is physically possible or not. M.E.G. personnel first witnessed this event on January 1st, 2020

Due to the nature of activation, each individual can receive up to one "wish." Culturally, members of Species 168 are permitted to sacrifice their items past the age of twenty-five (widely considered the age of adulthood), but no individual claims any knowledge relating to the item's origin. Personnel stationed within **Level 168** are currently conducting research on the well to determine its true nature and possible resource value.

</details>

Last Edited: Nov 2 2020

---

### **Addendum 168-B: Genetic Comparison of Species 168 and Homo Sapiens**

<details>
<summary>+ Access Limited to Level 168 Research Personnel</summary>

Testing conducted shows no discernible genetic difference between Homo Sapiens and Species 168. Species 168 is, in fact, human.

According to logical theory, Species 168 migrated throughout the Backrooms after an unknown stimulus dispersed them. Most members of the species eventually looped back to their original levels of origin, documented by the M.E.G. as typical wanderers. The few Species 168 members who had settled in **Level 168** were likely disconnected from the rest of the Backrooms due to the level's obscure entrances and survived independently for multiple centuries.

</details>

Last Edited: Oct 8 2020

---

### **Addendum 168-C: Tests Conducted With Level 168's Architecture**

<details>
<summary>+ Access Limited to Level 168 Research Personnel</summary>

The following logs show the results of multiple tests conducted on **Level 168**'s "well" between October 30, 2020, and January 1, 2021, under the direction of RB-168 Research Team Leader Dr. Jude Millet

Oct 30 2020

###### Experiment 168-E1

**Hypothesis/Goal**: To measure dimensions of the well.

**Status**: Partial Success

**Results**: Well measured 37.8 inches in diameter with a maximum deviation of 0.2 inches. Aboveground height measures approximately 33.2 inches, varying slightly depending on considered "ground level." Full depth could not be measured with available instruments.

**Notes**: Further experimentation into depth will be conducted soon.

Oct 30 2020

###### Experiment 168-E2

**Hypothesis/Goal**: To measure relative depth using a makeshift form of acoustic depth sounding.

**Status**: Failure

**Results**: One (1) empty metal thermos released into well. No auditory or visual confirmation of collision received.

**Notes**: N/A

Oct 30 2020

###### Experiment 168-E3

**Hypothesis/Goal**: To measure relative depth and environmental differences using a camera.

**Status**: Partial Failure

**Results**: One (1) standard-duty camera with light attached to 500-foot rope and released. Upon retrieval, camera appeared to be wet. Recovered footage shows no contact with water or ground. Well walls remain consistent in composition as depth increases.

**Notes**: Possibly another anomalous effect to add to The Well.
Further experimentation into the well's measurements has been temporarily paused, as experiments E1-E3 yield no significant findings about the well's origin, purpose, or functionality.

Nov 6 2020

###### Experiment 168-E4

**Hypothesis/Goal**: To measure the effectiveness of destructive tools on The Well and the surrounding area.

**Status**: Failure

**Results**: One (1) standard-use sledgehammer, one (1) chisel, one (1) wedge, one (1) shovel, one (1) jackhammer, and three (3) packs of dynamite were used in an attempt to cause significant damage to The Well. None of the methods resulted in any damage within a five-foot radius of The Well.

**Notes**: One (1) accidental Species 168 casualty occurred during dynamite testing. Edward Martin (37) unfortunately passed within minutes of the explosion from cardiac arrest. M.E.G. operatives were temporarily barred from testing on The Well by a group of Species 168 members. After negotiations, RB-168 ethics division representatives[^4] and Species 168 representatives agreed that testing may resume as long as proper precautions are enacted and experimentation schedules are cleared in advance.

Nov 30 2020

###### Experiment 168-E5

**Hypothesis/Goal**: To set a proper negative control for upcoming experiments.

**Status**: Success (Presumably)

**Results**: An anonymous volunteer B.N.T.G. member was informed of The Well's anomalous effect and was asked to release an item of great value into it. After promises of equal or greater compensation, the individual agreed. As expected, no result was observed.

**Notes**: Due to a miscalculation in resource supply, RB-168 was unable to reimburse the individual properly. The individual has been put on hold until sufficient supply is available for remuneration.

Dec 31 2020

###### Experiment 168-E6

**Hypothesis/Goal**: Preparation for The Well's "activation day."[^5]

**Status**: Success

**Results**: Two (2) volunteer members of Species 168 and two (2) B.N.T.G. volunteers stated their wishes (individual results are shown in Experiment 168-E7) and prepared to test The Well.

**Notes**: N/A

Jan 1 2021

###### Experiment 168-E7

**Hypothesis/Goal**: To set a positive control and test the capabilities of The Well.

**Status**: Partial Success

**Results**:
Helena Meyer (B.N.T.G. Employee) - Wished for "unlimited material resources" in return for a sentimentally significant necklace. Meyer received no immediate effect, but later reported receiving a package at her front door containing valuable supplies. The package was delivered daily until Meyer's eventual resignation from the B.N.T.G. and exiting **Level 168** in February of 2021.

Robert Doe (B.N.T.G. Employee) - Wished for "happiness" in return for a handful of collected coins. No direct effects were observed, but during postliminary measurements, dopamine and serotonin levels were noted to be extremely high. Doe's body did not show any adverse effects, even though further research confirmed the level of serotonin concentration to be fatal.

Remy Durand (Species 168) - Wished for "everlasting health" in return for an old diary. Biological analysis following the experiment showed high concentrations of interferons and p53 genes[^6].

Dorian Gamba (Species 168) - Wished for "my son back" in return for himself. Gamba climbed into the mouth of the well and released himself. Shortly after, a man recognized by a nearby group of elderly individuals of Species 168 as "Damian Gamba" was spotted. According to witness reports, Damian Gamba had been lost in a tragic lumbering accident years prior. Damian Gamba appeared extremely confused following his revival, remembering nothing since his incident.

**Notes**: The results of these experiments show that "wishes" can be interpreted in unconventional ways and yield extraordinary results. Most apparative wishes do not show an immediate effect, instead summoning the targeted item/object beyond the perception of involved parties. Especially interesting in the Dorian Gamba experiment, living beings and oneself can be sacrificed for the wish if deemed important. These aspects will be tested in the following years.

</details>

Last Edited: Mar 3 2021

---

### **Addendum 168-D: Timeline of Notable Events in Level 168 (2021)**

Below is a list of discoveries, minor conflicts, and notable events that have taken place within **Level 168** between January 1st, 2021 and December 31st, 2021.

###### Freshwater Harvesting Operations

In March of 2021, B.N.T.G. personnel located a large waterfall above a freshwater reservoir approximately three and a half (3.5) miles from Outpost P. B.N.T.G. employees reluctantly struck a deal with RB-168, promising access to the water in return for monthly allowances of basic supplies. A small ground-level irrigative canal began work in April and was finished by June. Over time, the canal was widened, with width ranging from 11 inches to 20 feet depending on location.

###### Residential Sector Fire / Death of Outpost Director Yi

On the night of July 18th, 2021, an unnamed member of RB-168 negligently discarded a live cigarette during a break from perimeter duty. Limited security footage from the night shows a fully developed flame by 20:38. Most personnel, stationed in the residential sector, were unprepared for the sudden spread of the fire from the southwest to the northwest corner of the village. All personnel were evacuated to Outpost P. Attached below is a transcript of Outpost Director Yi's interview recording at the time.

<details>
<summary>+ Access to Log Limited to Level 168 Research Personnel</summary>

**Background**: M.E.G. installed fire alarms activated during an interview between Jacob Yi and Victoria Hilbert (Species 168 Member) at Outpost P. Director Yi decided to assist evacuation efforts with Dr. Millet and other personnel.

> **[BEGIN LOG]** - 20:08 (Jul 18)
>
> **[EXTRANEOUS CONTENT REMOVED]**
>
> *Director Yi shuffles papers.*
>
> Yi: Thank you for answering these questions. I really hope we haven't been too harsh on you guys.
>
> Hilbert: It's certainly been a social challenge. The M.E.G. has been a little… overindulgent, if that can describe it. Most of the M.E.G. treats us like we're a completely different species. They have a few nice people, like you, but… in a broader context, I think you guys are mean. Sorry if that's offensive.
>
> Yi: It's okay. The M.E.G. has its faults, and I'll be sure to bring this up to the committee. Could you tell me about your experience with the B.N.T.G.?
>
> Hilbert: I think they're a lot nicer. They treat us like actual people. There have been times I've heard that one of the B.N.T.G. men defended someone from the M.E.G. men.
>
> Yi: I'm sorry about our employee who did that. Is there anything we can do to console you or compensate you at all?
>
> Hilbert: It's okay, but thank you.
>
> Yi: Okay… let's see here-
>
> *Fire alarms suddenly blare.*
>
> Hilbert: What's that?!
>
> Yi: It's the fire alarm. Excuse me for just a moment.
>
> *Yi picks up the recorder and looks outside.*
>
> Yi: I'm really sorry, Victoria, but I'll be back soon.
>
> Hilbert: It's fine. I'll wait here.
>
> Yi: Thank you.
>
> *Yi runs towards the Residential Sector and stuffs the recorder in his pocket. Following this, he presumably catches sight of Dr. Millet assisting in the evacuation of RB-168 personnel and heads over to help.*
>
> Millet: Jake! Thank goodness you're here. I still need to check the upper floors, but I think-
>
> Yi: Have you evacuated any of the buildings down there?
>
> Millet: South? That's where the fire's coming from. No M.E.Gs live there.
>
> Yi: One six eights?
>
> Millet: Uh, yeah, there are probably a few.
>
> *Yi walks off, presumably south.*
>
> Millet: Hey! Dude, you're gonna kill yourself! Come back here!
>
> *Yi has no response. Footsteps follow from behind, likely Millet's.*
>
> Millet: Whatever or whoever you're trying to save isn't worth this much, Jake.
>
> Yi: Would you risk your life to save me if I were in there?
>
> Millet: Seriously, this time. Species 168 and you are completely different.
>
> Yi: Really? What about the DNA analysis, huh? Remember the autopsy of that poor guy you blew up a few months back? Everything returns human.
>
> Millet: That's not the point. They're made as part of the Backrooms at this point. They're entities.
>
> Yi: Being backborn doesn't just automatically make you an entity.
>
> Millet: They don't even know what the word "Earth" is supposed to mean anymore. They aren't human. The rest of the base thinks exactly the same.
>
> Yi: Well, you and the rest of the base can go do your thing.
>
> *Yi opens a door and heads into a building. Fire can be heard crackling nearby.*
>
> Millet: Jake! Get back here!
>
> *A loud thump is heard. The recorder is later confirmed to have fallen from Dir. Yi's pocket. Sound continues to be recorded, but is much more distorted.*
>
> Millet: He's gotta go.
>
> *Millet is heard walking into the building. A crunch is heard, and the recorder fails to continue to pick up sound.*
>
> **[END LOG]**

</details>

The following morning, Species 168 firefighting crews, assisted by multiple B.N.T.G. personnel, were found to have contained the majority of the fires. Unfortunately, Base Director Jacob Yi perished during the accident, passing the title of Base Director to Research Team Leader Dr. Jude Millet by default.

In total, Species 168 faced thirteen (13) casualties, and M.E.G. Research Base 168 faced one (1) casualty.

###### M.E.G. - B.N.T.G. / Species 168 Ethics Conflict

<details>
<summary>+ Access Limited to Level 168 Research Personnel</summary>

Throughout October and November of 2021, M.E.G. personnel attempted to recruit B.N.T.G. and Species 168 volunteers for a second round of testing on January 1st, 2022. The M.E.G.'s plans to have a second testing phase faced backlash from Species 168 and stationed B.N.T.G. workers who collectively blocked access to The Well. RB-168, being much more technologically advanced, easily forced Species 168 into submission, resulting in the offering of five (5) volunteers.

</details>

Last Edited: Dec 31 2021

---

### **Addendum 168-E: Tests Conducted With Level 168's Architecture (Part 2, 2022)**

<details>
<summary>+ Access Limited to Level 168 Research Personnel</summary>

The following logs show the results of multiple tests conducted on **Level 168**'s "well" on January 1st, 2020, under the direction of RB-168 Assistant Research Lead Dr. Benedict Ferrier, overseen by Dir. Jude Millet.

Jan 1 2022

###### Experiment 168-E8

**Hypothesis/Goal**: To assess physical limitations of The Well

**Status**: Success

**Results**:
Aubert Jouve (Species 168) - Wished for "a 10% decrease in gravity for 10 minutes" as ordered by Dr. Ferrier.[^7] Gravimeters noted a precise 10% decrease in local free-fall acceleration throughout the entire level. Precisely 10 minutes after wishing, the effects faded abruptly.

Jacqueline Vasseur (Species 168) - Wished to "go to the Frontrooms" as ordered by Dr. Ferrier. Vasseur disappeared, but was later found in a catatonic state in her home, covered in blood and mud. Following treatment, Vasseur stated that the location she had been taken to "was only thinkable in the most vindictive of minds." No other commentary was provided.

Marcel Auclair (Species 168) - Wished to "die" as ordered by Dr. Ferrier. Auclair collapsed within seconds and could not be resuscitated. Autopsy revealed the cause of death to be cardiac arrest. Auclair was reported to have been frightened before his wishing and did value his life highly.

Laurent Urbain (Species 168) - Wished for "a detailed guide on how to escape the Backrooms" as ordered by Dr. Ferrier. Urbain later received a single sheet of paper at his home with the words "YOU DON'T" written in black ink. The paper was taken to Outpost P for study.

Rafael Noyer (Species 168) - Was ordered by Dr. Ferrier to wish for "time to reverse by 10 minutes." In retaliation, Noyer stated that he had already done so multiple times. Upon receiving force from M.E.G. operatives, Noyer instead likely wished for the implied death of Dr. Ferrier, who displayed effects of severe benzodiazepine overdose before losing consciousness. Medical teams arrived in an attempt to treat Dr. Ferrier, but were not able to revive him from his later-found hypoxic condition. Post-mortem autopsy revealed an extremely high concentration of gamma-aminobutyric acid[^8] in Dr. Ferrier's brainstem, causing respiratory failure and death. Noyer was promptly terminated following the discovery. Following the experiment, all timekeeping devices were noted to be an hour and ten minutes behind M.E.G. Standard Time.

**Notes**: It may be considered that the "well" is in fact an entity or a vessel for one. In the case that it is so, it can be considered passive and intelligent, as it has been shown to be able to make informed and complex decisions. Biology, as before, can be altered through wishing. Fundamental physics can now also be altered through wishing.

</details>

Last Edited: Jan 1 2022

---

### **Addendum 168-F: Governmental Hierarchy Changes in Level 168 Throughout 2022**

Following the Noyer incident, Species 168 began riots and pushed M.E.G. personnel out of **Level 168**'s central hamlet. On January 2nd, 2022, RB-168 personnel stormed the Species 168 settlement and restrained/terminated all individuals in the town. Due to this event alone, the Species 168 population dropped from 247 to 198 individuals. Following the execution of Species 168's government leaders, RB-168 leaders placed a totalitarian government system upon the entirety of **Level 168**, restricting Species 168 to the Residential Sector.

###### January 4, 2022

Due to ethical concerns, remaining members of Species 168 were provided with sufficient nutrient and hydrative sustenance. Surveillance and mobility restrictions, however, were not lifted.

###### April 5, 2022

A group of twelve (12) men under the leadership of Julien Chavanne were found in the library of Species 168's servicing sector. Chavanne's group, self-referred to as "The Brothers Against[^9]" in writing, had plotted against the M.E.G. since March 1, 2022, planning to use violence to drive RB-168 personnel out of **Level 168**. Written documents and weapons were found hidden throughout the building, recording the men's plans to overrun Outpost P. Selected excerpts of such documents can be accessed below.

<details>
<summary>+ Access Selected "The Brothers Against" Exerpts</summary>

"The injustice presented by these terrorists cannot be comprehensibly put into words. Although we mean no harm, this group has taken matters much too far and must be suppressed."
- Julien Chavanne, Leader of "The Brothers Against"

"The unprecedented acts of violence upon our peaceful civilization cannot be met with simple stagnation or obedience. Due to actions taken beyond our ability, we are simply required to declare conflict against our oppressors to settle our disagreements. We will march with the intention of exiling the foreign from our native lands and will do so until we have succeeded or failed."
- Barthelemy Dubois, Second-in-Command of "The Brothers Against"

"We must leave our mark, convey our words, to the group calling themselves the 'M.E.G.' They have not realized the cruelty they display to our kind, the destruction they have caused, the lives they have discarded without reason. They have hung the leaders among us and left us not a word about how we will be governed."
- Lucian Raynaud, Member of "The Brothers Against"

</details>

Following the discovery, two (2) men committed suicide, while the remaining ten (10) were publicly executed.

###### April 6, 2022

In retaliation for the executions, forty-two (42) assorted individuals of Species 168 overpowered M.E.G. security personnel on site and gained access to firearms. Due to ballistic inexperience, these arms did not significantly benefit the riot, which was quickly crushed within minutes. Crossfire resulted in the deaths of six (6) Species 168 members and a total of three (3) RB-168 personnel. Armed operatives were ordered to shoot to kill.

###### May 30, 2022

B.N.T.G. employees, drained of their primary trading partners within the level, contacted RB-168 regarding the possible relaxation of their restrictions on Species 168. The base declined to lighten any restrictions.

###### June 2, 2022

Remaining B.N.T.G. personnel contributed to an escape attempt, distracting security operatives while clearing a path for Species 168 escapees. The plan largely failed, resulting in the assassination of eight (8) B.N.T.G. personnel and two (2) members of Species 168. It may be noted that one (1) Species 168 member was absent during the following day's head count.

###### June 15, 2022

Auditory recording hardware is placed throughout **Level 168**. Motion-detecting cameras were also installed surrounding the village.

###### June 29, 2022

A human figure was found traversing the Northern peaks of **Level 168**. Security operatives were immediately dispatched to the location. The individual was later confirmed to have successfully outrun personnel, but was found deceased from injuries in [[level-277|Level 227]].

###### August 11, 2022

A group of thirteen (13) women and children escaped M.E.G. custody during a riot on the same day. The team headed into **Level 168**'s more densely forested area, residing in a cave for multiple days. On August 13, M.E.G. search teams located the group's dwelling and captured all thirteen individuals. Around this time, an incarceration plan was developed to punish rule-breaking individuals without lowering the Species 168 population. The escapees were placed into a makeshift prison within Outpost P.

###### December 8, 2022

Nearing a year in captivity, Species 168 no longer appears to constantly conflict with M.E.G. personnel. Psychological surveys have been scheduled for January 3, 2023.

Last Edited: Dec 31 2022

---

### **Addendum 168-G: Current State of Level 168**

The following video file was received and transcribed by M.E.G. [[level-3|Base Gamma]]'s cloud database on January 1, 2023.

**Background**: No information filed for this query. (Metadata associated with the file confirms time, location, and camera model. Footage was recorded from security personnel body camera footage.)

> **[BEGIN LOG]** - 21:22 (Dec 31)
>
> *The sun appears to be setting. The bodycam wearer and two other operatives head towards the central hamlet of **Level 168**.*
>
> Operative 1: You'd think they'd relax on us after they haven't caused any trouble for what? 4 months now?
>
> Operative 2: I know, right? Straight from Christmas to the field.
>
> Operative 1: Any idea on your New Year's resolutions?
>
> Operative 2: Uh… get a promotion?
>
> *The two operatives chuckle.*
>
> Operative 2: You?
>
> Operative 1: Nope. What about you, Tommy, hm?
>
> *Body cam footage turns to the two operatives. The body camera operator, presumably Thomas Tsakiris, responds.*
>
> Tsakiris: Uh, no, not exactly. I don't do that kind of stuff.
>
> Operative 2: Mmm, alright.
>
> *As they move closer to the village, Dr. Millet can be seen waving the trio over.*
>
> Millet: Okay, one of you here, and the other two over there.
>
> *Operatives 1 and 2 head to the left. Millet pats Tsakiris on the back.*
>
> Millet: Over here.
>
> *Tsakiris walks over. The sky seems much dimmer now.*
>
> Tsakiris: Excuse me, but how long is this shift again? I used to handle mornings until today.
>
> Millet: Just until midnight. Two and a half hours.
> *Tsakiris nods, and Millet walks away.*
>
> **[EXTRANEOUS CONTENT REMOVED]** - 23:07
>
> *Tsakiris walks forward. Many paces behind him, a flower pot falls from a balcony. Tsakiris takes out his handgun and enters the structure. The interior of the building is dark.*
>
> *Tsakiris heads up a flight of stairs. At the top, he finds nothing. He begins to head down until he is struck by an unknown object. Bodycam footage shows an abrupt fall.*
>
> Male Voice: Got him. God… he has one of those shooter things again.
>
> *A dim lantern turns on, and a hand reaches over to pick up the gun.*
>
> Male Voice 2: What now, Pierre?
>
> *The first voice responds.*
>
> Pierre: Tie him up. Don't hurt him, but make sure he can't talk. I'll take his stuff.
>
> *Pierre and the other man remove Tsakiris's belt, vest, and empty his pockets. Pierre puts on the vest and belt before heading down. Bodycam footage is still viable.*
>
> *For the next three (3) minutes, Pierre heads towards the center of the village. By now, visibility is almost completely diminished due to the lack of lighting. Pierre soon reaches a moderately-sized townhouse and knocks. A woman answers the door.*
>
> Woman: They're ready, just down the hall.
>
> *Pierre heads past the woman and into a larger indoor living space. A group of five (5) men is gathered in the room.*
>
> Man 1: Blanchet, what's the plan?
>
> Pierre: We defend until we can escape.
>
> *Nods and murmurs of agreement around the group.*
>
> Pierre: Be ready soon. They are arriving as we speak.
>
> *Pierre heads out of the house and into the town square. A young girl emerges from a nearby housefront and heads towards Pierre. He removes the vest and places it face up on a small monument in the center. She sits next to the vest.*
>
> Pierre: Oh, Liana… Isn't it a bit late for you to be up right now?
>
> Liana: Uhm, sorry. I couldn't go to bed, and I was thinking about Uncle Rafe and Dad and where they went, and I heard you walking here.
>
> Pierre: …You should get some rest.
>
> Liana: What about you? Wish day is tomorrow, right? Also, what's this?
>
> *Liana taps the camera on the vest. She fidgets with it until it falls off. It falls to the ground.*
>
> Liana: Oh no! Pierre, I'm really sorry-
>
> Pierre: It's okay. I found it somewhere. I think one of the research people left it.
>
> *Liana picks it up and inspects it.*
>
> Liana: What is it? Is it dangerous? Can I have it?
>
> Pierre: I don't think so, but I guess you can have it…
>
> Liana: Thanks, Pierre.
>
> *She stuffs the body camera into her pocket. A large parade of over one hundred individuals soon makes their way to congregate around Town Square. They carry handheld/makeshift weapons and lanterns.*
>
> Man in Crowd: Blanchet, what's the Chavanne girl doing?
>
> Pierre: Come on, Liana, you should get inside now.
>
> *Liana heads back to her house, waving. She carries the body camera with her. She climbs a few flights of stairs and reaches a room with a single bed. The camera is placed next to a windowsill, pointing out onto Town Square.*
>
> *From the window, M.E.G. security operatives can be seen entering the main plaza of the Town Hall. Pierre appears to be leading the group and points beyond the village, apparently speaking. A blunt crack sounds, and Pierre falls to the ground. The rest of the civilians run towards the source.*
>
> Liana: Pierre?
>
> *The next few minutes show the fight between Species 168 and M.E.G. security guards. Within moments, backup personnel arrive to contain the riot, pushing Species 168 further back towards the village center and leaving Town Square behind them. Liana heads down the stairs and onto the now-mostly empty Town Square.*
>
> *The main plaza is littered with a few bodies scattered about. Liana heads towards Pierre. She sticks the camera into a shallow coat pocket.*
>
> Liana: Pierre? Hey?
>
> *She notices the bullet hole and blood around Pierre's lower neck.*
>
> Liana: Did you fall? Answer me!
>
> *She shakes him. A few tears fall. Liana stands up and runs toward the village's southeast sector. Five (5) minutes later, she locates The Well. Gunshots and shouts sound nearby. Liana sits down with her back to The Well.*
>
> Liana: I wish… I wish we could go back to how it was before. I'm sorry, Pierre. I'm sorry, Mom.
>
> *Liana reaches into her coat pocket and takes out a coin. She takes a deep breath. Suddenly, an M.E.G. officer spots her.*
>
> Operative 1: Hey, kid, step away!
>
> *A shot rings out, and the coin falls from her hand. The bodycam falls from the coat pocket with a thud, slowly being enveloped in a pool of blood. Footsteps increase in volume before the video abruptly cuts out.*
>
> **[END LOG]** - 12:01 (Jan 1)

---

« [[level-167|Level 167]] | Level 168 | [Level 169](https://backrooms-wiki.wikidot.com/level-169) »

---

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[level-168|Level 168 - "The Wish Comes True"]]" by penutbuteraples, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[level-168|https://backrooms-wiki.wikidot.com/level-168]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/level-168">Level 168 - "The Wish Comes True"</a>" by penutbuteraples, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/level-168">https://backrooms-wiki.wikidot.com/level-168</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

> **Filename**: 168pba
> **Name:** File:Cirque de Gavarnie, Haute-Pyrénées, France.jpg
> **Author:** Benh LIEU SONG
> **License:** CC BY-SA 2.0
> **Source Link:** [https://commons.wikimedia.org/wiki/File:Cirque_de_Gavarnie,_Haute-Pyr%C3%A9n%C3%A9es,_France.jpg](media/_external/commons.wikimedia.org/594c9b8613-File-Cirque_de_Gavarnie,_Haute-Pyr%C3%A9n%C3%A9es,_France.jpg)

> **Filename**: 168pba1
> **Name:** File:2019 - Parc national des Pyrenees - Gavarnie.jpg
> **Author:** Moahim
> **License:** CC BY-SA 4.0
> **Source Link:** [https://commons.wikimedia.org/wiki/File:2019_-_Parc_national_des_Pyrenees_-_Gavarnie.jpg](media/_external/commons.wikimedia.org/dcaa11cf91-File-2019_-_Parc_national_des_Pyrenees_-_Gavarnie.jpg)

> **Filename**: 168pba2
> **Name:** File:WLE - 2018 - Parc national des Pyrenees - Cirque de Gavarnie - 2.jpg
> **Author:** Moahim
> **License:** CC BY-SA 4.0
> **Source Link:** [https://commons.wikimedia.org/wiki/File:WLE_-_2018_-_Parc_national_des_Pyrenees_-_Cirque_de_Gavarnie_-_2.jpg](media/_external/commons.wikimedia.org/036fbd79ee-File-WLE_-_2018_-_Parc_national_des_Pyrenees_-_Cirque_de_Gavarnie_-_2.jpg)

> **Filename**: 168pba3
> **Name:** File:Lusignac 24 Vue W du village 2014.jpg
> **Author:** JLPC
> **License:** CC BY-SA 3.0
> **Source Link:** [https://commons.wikimedia.org/wiki/File:Lusignac_24_Vue_W_du_village_2014.jpg](media/_external/commons.wikimedia.org/f39ba52993-File-Lusignac_24_Vue_W_du_village_2014.jpg)

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . Along with fourty-two (42) temporary resident M.E.G. and B.N.T.G .-aligned individuals.
[^2]: 2 . Unimportant entities typically limited to a single level or area.
[^3]: 3 . Which lands on January 1st of every year
[^4]: 4 . Consisting of Research Team Leader Dr. Jude Millet, Outpost Director Jacob Yi, and Exploration Specialist Susanna Lisenkov
[^5]: 5 . Commonly used term by members of RB-168 to refer to January 1st and The Well's effective period.
[^6]: 6 . Responsible for viral and cancerous illnesses, respectively
[^7]: 7 . For brevity, items of sacrifice were not specified during Experiment 168-E8. Information may be accessed at RB-168 (See Entrances and Exits ).
[^8]: 8 . Also known as GABA, gamma-aminobutyric acid is an inhibitory neurotransmitter capable of relaxing the brain. Certain drugs target GABA pathways to offer a relaxing effect, but Dr. Ferrier's overdose resulted in slowed brain function and lethal respiratory depression.
[^9]: 9 . Translated from "Les Frères Contre"

<details>
<summary>Credits & license</summary>

Info Content Warning : Death. Lots of it. Written by penutbuteraples Made for Wish #97: "I wish somebody would write a page about wishes." Other Page s by me: Level 2.1 - "Locked" Longer article than my usual, but fun to write nonetheless. (Submitted a little over exactly 10 hours before deadline.) Thanks to PandaPeaPorg for clearing the page! Close

</details>

<details>
<summary>Source & license</summary>

‡ Licensing / Citation ‡ Hide Licensing / Citation Cite this page as: " Level 168 - "The Wish Comes True" " by penutbuteraples, from the Backrooms Wiki . Source: https://backrooms-wiki.wikidot.com/level-168 . Licensed under CC BY-SA-3.0 . _ + Embed citation as HTML - Embed citation as HTML "<a href="https://backrooms-wiki.wikidot.com/level-168">Level 168 - "The Wish Comes True"</a>" by penutbuteraples, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/level-168">https://backrooms-wiki.wikidot.com/level-168</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>. Filename : 168pba Name: File:Cirque de Gavarnie, Haute-Pyrénées, France.jpg Author: Benh LIEU SONG License: CC BY-SA 2.0 Source Link: https://commons.wikimedia.org/wiki/File:Cirque_de_Gavarnie,_Haute-Pyr%C3%A9n%C3%A9es,_France.jpg Filename : 168pba1 Name: File:2019 - Parc national des Pyrenees - Gavarnie.jpg Author: Moahim License: CC BY-SA 4.0 Source Link: https://commons.wikimedia.org/wiki/File:2019_-_Parc_national_des_Pyrenees_-_Gavarnie.jpg Filename : 168pba2 Name: File:WLE - 2018 - Parc national des Pyrenees - Cirque de Gavarnie - 2.jpg Author: Moahim License: CC BY-SA 4.0 Source Link: https://commons.wikimedia.org/wiki/File:WLE_-_2018_-_Parc_national_des_Pyrenees_-_Cirque_de_Gavarnie_-_2.jpg Filename : 168pba3 Name: File:Lusignac 24 Vue W du village 2014.jpg Author: JLPC License: CC BY-SA 3.0 Source Link: https://commons.wikimedia.org/wiki/File:Lusignac_24_Vue_W_du_village_2014.jpg For more information about on-wiki content, visit the Licensing Master List .

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/level-168)
