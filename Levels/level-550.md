---
title: "Level 550 - \"Really Lost Media\""
slug: "level-550"
source_url: "https://backrooms-wiki.wikidot.com/level-550"
type: "Levels"
wiki_tags: ["_cc", "_licensebox", "_title", "level", "mystery", "rewritten", "sd-class-?"]
rating: 25
revision: 13
updated: "13 Nov 2026 18:02"
level_class: "Class ?"
word_count: 5912
image: "media/level-550/screenshotbacktube-alt.png"
aliases: ["Level 550 - \"Really Lost Media\"", "level-550"]
---

# Level 550 - "Really Lost Media"

> [!abstract] Level 550 - "Really Lost Media"
> **Type:** Level · **Class ?** · **Rating:** +25
> Updated 13 Nov 2026 · rev 13 · 27 min read
> **Tags:** `level` · `mystery` · `rewritten`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/level-550)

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



## @ **mango12** | AKA no ping me pls

**Michel**  Yesterday at 01:07 AM
SANDY SANDY WAKE UP YOU WONT BELIEVE

**mango12**  Yesterday at 01:07 AM
what what dude

**Michel**  Yesterday at 01:08 AM
do you remember that one “what is that” video?

**mango12**  Yesterday at 01:09 AM
yes why?

**Michel**  Yesterday at 01:11 AM
JUST LOOK

![[media/level-550/screenshotbacktube-alt.png|screenshotbacktube-alt.png]]

**mango12**  Yesterday at 01:12 AM
tf
wait
see if this is the same video or if it's just clickbait

**Michel**  Yesterday at 01:18 AM
sandy
what the hell is this
I can't tell if I was inside the video or a replica
staying in it wuz too crazy
and at the same time a strange sensation
idk how to explain

**mango12**  Yesterday at 01:21 AM
?

**Michel**  Yesterday at 01:23 AM
can you just come over tomorrow?
we can test this together so that you'll understand it better"

**mango12**  Yesterday at 01:25 AM
???
that'd be stupid
tell the meg to look into this, we're just teens

**Michel**  Yesterday at 01:26 AM
nahh
this is no different than the other times we've uncovered other lost media
trust me, it won't even hurt
pleaseee this is one of the most iconic pieces of lost media
didn't you say that we always discover the things nobody else can?
if we don’t go now it could disappear again or whatever and we'd lost the chance
in case something happens, I'll be documenting everything

**mango12**  Yesterday at 01:28 AM
ok you convinced me
but if I die, I'll kill you

---

## Record Log

**Recorder:** Michel Baskerville
**Recorded:** Sandy Cooper
**Video Name:** We found "Who is That?.mp4" but as a Backrooms level.

---

**Baskerville:** Well. We are recording this to ensure the video is saved to prevent it from getting lost again. Just so you people know.

**Cooper:** We haven't even found it yet.

**Baskerville:** Ok guys, I should explain what's going on here. Basically, I found this one, "Who Is That" video that I reckon turned into a possible new level. So I'm trying to get my friend to enter this level through my computer.

*[The recording is paused.]*

**Baskerville:** AHA! Well… Good luck in there, Sandy.

**Cooper:** Huh? So… this stuff is really-

**Baskerville:** She's waiting for you, go ahead.

*[Cooper sighs.]*

**Baskerville:** And for the sake of God, don't forget our plan.

**🖱️🎥**

*[Cooper noclipped into the video without any kind of transition.]*

**Baskerville:** Sandy, can you hear me? Look for Georgia!

**Baskerville:** Ok, guess not.

*[Cooper looks around the environment and the girl. She holds her hands and smiles at him.]*

**Georgia:** Hii, let's go.

**Cooper:** Hey, sure.

*[Georgia extended her hand to Cooper, putting his hand upon hers.]*

**Cooper:** So.. Are we gonna go to that park?

**Georgia:** Finally, I've been waiting for you to ask. It never seemed like you cared.

**Cooper:** I had predictions about where we could go.

**Georgia:** *[laughs]* I'm so anxious to test that roller coaster and to make the most of it before ending.

**Cooper:** Me too, if nothing goes wrong here.

**Georgia:** *[laughs]* True.

**Baskerville:** And these options?

**🖱️⏩**

*[Everything around the environment happens quickly.]*

*[Cooper and Georgia's voices are inaudible.]*

**🖱️⏪**

*[Everything around the environment happen slowly.]*

**Cooper:** Michel?

**Georgia:** What-

**🖱️⏸️**

*[Everything in the environment freezes, even Cooper and Georgia.]*

**🖱️▶️**

*[Everything in the environment changes back to its normal state.]*

**Cooper:** What the hell…

**Georgia:** Don't tell me something is wrong here.

**Cooper:** *[sigh]* It's nothing. You know how to take a shortcut to the park, right?

**Georgia:** I think so. Let's go there.

*[They enter the alley.]*

**Cooper:** Good choice. Here it really looks like a fast way.

**Georgia:** *[laughs]* Probably it is.

*[Posters come into sight on the walls. Cooper swiftly covered Georgia's eyes and pulled her away.]*

**Georgia:** Hey, stop. What are you doing?

**Cooper:** You’ll see. Just stay quiet.

*[Cooper stepped away from it, he hurriedly tried to run out of the alley, taking Georgia with him. The place extended itself and replicated posters materialized on the walls.]*

**Georgia:** Why are we running? Let me see!

**Cooper:** Chi-chill out Georgia. Yo-you will ruin the surpri-

**Georgia:** Let go of me!

*[Georgia pushes Cooper.]*

**Cooper:** These posters are dul-

*[Georgia notice the posters.]*

**Georgia:** My sisters?

**Cooper:** Ignore it. Come on Georgia, what a joke these posters are.

*[Georgia stepped away slowly, her eyes rapidly darting from one poster to the next.]*

**Cooper:** Hey!

*[Cooper runs towards her. Georgia stumbles over a half-broken manhole and falls down onto the ground.]*

**Georgia:** Help me! Get me out of here!

**Cooper:** Georgia! Hold my han-

*[She crosses it as if she were being pulled by something inside the depth of the manhole.]*

**⚙️🔁**

*[The looping option was unintentionally selected and the video began to repeat.]*

**Georgia:** Hii, let's go.

**Cooper:** The fuck is happening? Michel? Get me out of this fucking place!

*[Meanwhile, Baskerville tried to deactivate the option, and he even tried to close the video, however neither worked.]*

**Baskerville:** Sorry, I'm trying, but nothing's working!

*[**Addendum:** The video repeated itself multiple times. During this period, there was nothing relevant to log.]*

*[Last Loop]*

**Georgia:** What's wrong?

**Baskerville:** I'm gonna scream.

**🖱️❌**

*[The video is closed successfully, returning Cooper to his entry point.]*

**Cooper:** Wha-what fuck was that?

**Baskerville:** Sandy help. The video just began glitching out of nowhere!

**Cooper:** Ne-never ever think up a test of these fucking thin-

**Baskerville:** Relax, I controlled the video a little bit, and I just sped up more to advance to final scenes.

**Cooper:** I kin-kinda feel a guilty. I know she doesn't even exist, bu-but even so, I still feel guilty.

**Baskerville:** It's ok, you can get some water from the kitchen and rest. I'm just gonna check the recor-

**Cooper:** Michel, we're NEVER doing this again.

**<END LOG>**

---




<details>
<summary>Level Entry 550</summary>

> [!danger] Survival Difficulty
> **Survival Difficulty**
![[media/_external/live.staticflickr.com/ea5a521044-3442714108_d968afca5e_b.jpg|A black and white city picture]]

*The thumbnail from the video. The source of this image is based on screenshots of the video recommendation on the platform.*

## Video History

**Level 550** is a 5-minute video titled "What is that? - YOUTUBE LOST MEDIA FOUND!!!", which was previously hosted on the website YouTube.[^1] However, the video ended up being deleted and no copy of it was found, consequently becoming a piece of lost media.[^2] Therefore, recent discoveries suggest that it has resurfaced on BackTube.[^3] There's not a clear reason about how that happened; yet theories indicate that after the original video deletion, it was transferred automatically to the platform as an entrance to the new reality.

The individual who posted the video on YouTube goes by the username “Alvini Projects", whose channel had over 2000 subscribers. The channel focused on their daily routine, but the viral video theoretically deals with a mysterious message about disappearances. The video rose in popularity after people in the [[the-frontrooms|Frontrooms]] theorized that the uploader's disappearance[^4] was related to the deletion of the original video.

When Alvini Projects’ original video was mirrored to the Backrooms, the posting channel name was altered to 'user191892,' and their profile picture was changed to a photo of [[level-0|Level 0]]. When searching for the post, one will not find it among the top search results. The video's layout does not present interaction options at any attempt, such as the like, dislike, share, and comments section. The views count and the posting date constantly change with each appearance of the video, possibly indicating each instance is a unique reupload. When one clicks on the video, it will start playing on the device, and then the user will noclip into the video.

Currently on the Backtube, there were also speculations that Alvini created a channel with the namesake and posted a video that explained **Level 550**, though it was also deleted alongside the channel for unknown reasons. Allegedly, copies of this video that are posted were also removed. Information stated in this video is not known, as the topics are clarified through more incomprehensible and enigmatic clues, and the uploader has not since given more responses.

## Video Details

The environment both in the original video and in the replicated video has shades of gray, reminiscent of aspects of the old recordings from the late 19th century to the mid-20th century. The landscape consists of a self-contained, medium sized city, with various buildings. Upon entering any structure, wanderers will be teleported back to the main city area.

The content features the lead character named "Georgia," who drives the plot towards her manhole fall if one doesn't notice this confined space or by dint of random causes otherwise. Her personality and behavior in the original video are also replicated in **Level 550**, treating the wanderer as the recorder character.

As shown in the video, in the level also are cars that follow the streets, people, and animals likewise. Usually, extra characters merely walk throughout the level passively, interacting with other characters around them. The individual cannot interact with these entities, they will act as if no one is present. Should the wanderer touch any entity or even the main character, they will pass through them, as if [[phenomenon-5|no-clipping]].

Attempts to contextualize the video tend to induce a trance state within the subject. However, the majority of people who watched or witnessed the video described the experience as an uncomfortable episode and did not recommend viewing it to others. The original video was revealed to have been edited; however, people still report feeling as if the emotional state was tied to the emotional or the main character. The exact cause of this effect remains unknown.

There are several disputes regarding this level, with many people believing the existence of this level and the video is nothing more than an urban legend or a creepypasta.[^5]

</details>

---

## **. . .**






![[media/vivamusludio/door.png|door]]**BACKDOOR** Backrooms' #1 Chat & Forum Archived at: 2022-06-02 14:38:47

**[michel3292]:** what's up, what's up! is this chat still active? I saw you guys always inquiring into a bunch of the levels so I'd like to ask some help with an investigation of mine
**[suzentdice]:** Hi
really not much
we still use it once in a while
but you still can ask us
**[michel329]:** I actually have a level in mind
it's a the "who is that" lost media from the frontrooms that became a level
do you know what I'm talking about?
when I sent a gmail to the video creator, he didn't even reply. Maybe it's a fake email but I don't know
**[suzentdice]:** I know that, but what do you want to know?
**[michel329]:** do you people have any updated information about its creator?
**[suzentdice]:** let me see, we had a discussion about this video and found some things
hold on, I can't find it.
just a moment
@superstar1980
**[superstar1980]:** Yeah?
**[suzentdice]:** You have that interview of Cassian?
**[superstar1980]:** Of course! Gimme a sec.
though don't expect much because I only saved part of it.

<details>
<summary>Open the file</summary>

**Interviewer:** Henry Canner
**Interviewee:** Cassian Philips

---

**Henry:** Hello Cassian. I would like to thank you for participating in this interview.

**Cassian:** Hey Henry. Actually, thank you for calling me.

**Henry:** You were invited to participate because your video is being discussed quite a bit around here.

**Cassian:** Oh, the one which is now a place of this world, right? That grey film?

**Henry:** Exactly. How do you think that turned into a level? Or… do you know how this happened?

**Cassian:** I…

[…]

**Cassian:** dunno.

**Henry:** Alright. Did you want to transmit any message on this video? Because… this sparks curiosities about what's going on which makes it dissimilar to your other videos, I suppose.

**Cassian:** So, I wanted to bring subliminal messages to say, quote unquote, how people are vanishing as designated to anyone who comes here. It's not always being in the sense of you falling in the manhole, but exactly to emphasize the passage from one world to another world.

**Henry:** Could you clarify a bit more about the character being pulled by something hidden? I don't think it has to do with noclipping.

**Cassian:** A metaphor I wanted to implemen-

**Henry:** Sorry. What do you mean?

**Cassian:** Look, in the scene that Georgia saw those posters, she walks backwards when watching, right?

**Henry:** mm-hmm

**Cassian:** It's this reality "pulling" her just like an electromagnet.

**Henry:** Ohh, so what you talked about makes sense.

**Cassian:** And you know, in the normal world, my video became famous when people were high-key worried about their acquaintances vanishing, and noted something could be kidnapping them. I even put enigmatic warnings at the ending of the video about these people. The video was deleted, and even then, no one had enough answers.

**Henry:** Didn't these details appear in the level?

**Cassian:** Seemingly not.

**Henry:** What motivated you to not tell them about the character landing up in the Backrooms in an explicit way?

**Cassian:** I'd assume they wouldn't believe in these things. I think that enigmatizing makes the people have interest in it.

**Henry:** When the character falls in the manhole, people walk and don't seem to realize this. Was this an error?

**Cassian:** This is another detail I wanted to stand out. Actually, this means another people don't see anyone tripping and noclipping to this world, akin to being discreetly kidnapped. It feels as though we cannot do anything to help them beside dispair ourselves later.

**Henry:** Ok… By the way, what led you to delete the video?

[…]

**Henry:** Huh? Cassian?

**Cassian:** Hm? I'm sorry. I'm just overthinking.

**Henry:** No, no problem. Just.. reply to the question, please.

**Cassian:** What's the question?

**Henry:** What led you to delete the video?

[…]

**Cassian:** I didn't delete it… someone else did. *[talking slowly]*

**Henry:** But are you sure of it? Really wouldn't there be anyone responsible for it?

**Cassian:** When I looked at YouTube notifications to see…

[…]

**Henry:** When you looked at YouTube notifications to see?… Was there something about the deletion of the video?

**Cassian:** No.

**Henry:** Ok, and how did you manage to access YouTube, considering here it is impossible?

[…]

*[Henry shake his hand to Cassian's face.]*

**Henry:** Are you okay?

[…]

**Cassian:** Wirings…

[…]

**Cassian:** Longer su…

**Cassian:** rface…

**Cassian:** Connect…

[…]

**Henry:** Cassian?

**Henry:** Cas-

**Cassian:** Oh? Hello, you can talk to me.

**Henry:** The wirings you said. Is it connected to this longer surface?

**Cassian:** Hi? I can't pay attention. My bad.

**Henry:** Do you make connections of wiring to a longer surface?

[…]

**Cassian:** Interconne…

[…]

**Henry:** We can continue another day if you want.

**Cassian:** Yes. I think I need some time.

---

</details>

**[suzentdice]:** Ty
**[michel3292]:** i already saw that on BackTube
**[suzentdice]:** Oh sorry, we don't have much to say
these things are only things we have
but we don't know if that's truly reliable
**[michel3292]:** it's okay
i wished i also knew more answers regarding the creator
what if Cassian went too far and vanished without a trace?
**[suzentdice]:** or he did the interview and left it behind, living the rest of his life normally
**[michel3292]:** but why did he have to vanish? why can't we talk about these things?
this doesn't matter anymore since we already are in the Backrooms
we are being silenced, everybody
there is even a way to contact other people beyond this reality since he've done that video to just alert frontrooms people, I assume
probably there is a place having an "artificial satellite" connecting to earth? hence he mentioned wirings connected to any surface
which means this surface can even be the frontrooms
is there an exit in this place?
wait, being a level, doesn't anybody still manage to find this normal video?
**[suzentdice]:** No, not even here
Chill out, maybe it's just a random meaningless video.
**[julianrobert23]:** are you a lost media searcher too?
**[michel3292]:** yeahhhh how did you guess? did I ask too many questions?
**[julianrobert23]:** that's what we do, lol. they ask a lot wanting to know about something.
I used to watch lost media videos.
**[michel3292]:** OMG
Would you want to investigate this one with me?
**[julianrobert23]:** are you talking about 550?
I've never watched this because people say not to watch it, but I've accompanied some videos about it too.
that interview is one thing i know
**[michel3292]:** eeh, my friend got scared from this idk why
**[julianrobert23]:** when the girl falls in that manhole, I wonder what is really inside it, Level 0?
**[michel3292]:** huh u unironically gave me a nice idea, I will try to enter it while recording
I reckon no one has talked about this yet
i'm good at noclipping so I must noclip to fit there but idk if this can work
if I could find it again, obv
what if that leads to another place that hasn't been discovered?
**[julianrobert23]:** I'd rather you not do it because we don't know what could happen.
**[michel3292]:** don't worry, the video isn't that disturbing. And I want to know what'll happen.
I ain't think this video is soo disturbing
**[julianrobert23]:** Good luck.
**[michel3292]:** I appreciate it so much!
**[END OF ARCHIVED CHATLOG]**






Note: This joirnal is the last known message left behind by Cassian Philips.

I participated in an interview about my video. Strangely, I couldn't say some of the things I wanted. It felt like my mind just refused to focus on certain things. I did manage to express some of what I wanted to say, but others were left incomplete. Henry understood me, so he rescheduled it for another day. I've relieved, for a little while.

Other people asked me about what I meant, about how the video turned into another piece of this world, etc. I tried to explain what I knew, but that shit happened again, so I just said I was not in the mood. That was shameful, but I couldn't help it. There was no point, and more and more people are always asking me the same. A couple of people think I want to devastate them, but I have no intention of doing so. Then I began to ignore these questions and move on with my life, it was no use though.

The more I stay in silence, the more they demand explanations. Now, I was even affected by typing as well, cutting short the words that would answer them without wanting to. I tried everything to delete that video again, but I couldn't. Why? I don't understand, nothing else was really working. Rather than that, even with my problem, I opt for trying to take everything I managed to tell out of me since, unfortunately, I might as well do it. Well, I assume they thought I was crazy or illiterate. To save face, I lied and said thats the way I usually think.. At least, they've demonstrated understanding of me.

Eventually the next interview arrived. I told even more than before but started feeling a regret sensation as if I shouldn’t be telling. My mind was probably trying to warn me, but I didn't understand why it did that. I still couldn't talk about everything, even though I spent so much energy. So yes, he didn't comprehend anything, nor would anyone else do.

I shall continue trying as far as I am able. I don’t know if anything I do can change things. But I’ll keep trying.






## Record Log

**Recorder:** Michel Baskerville
**Recorded:** Michel Baskerville
**Video Name:** Entering the Manhole.

---

**Baskerville:** I know, took me a long time to find this video again, but here is it. For a better visualization, I'll use my camera glasses.

🖱️🎥

**Georgia:** Hii, let's go.

**Baskerville:** Hi? Did you not remember me?

**Georgia:** Huh? What are you talking about?

**Baskerville:** Nevermind.

*[The rest of the recording was trimmed.]*

**Baskerville:** Am I tripping or that guy-

*[Bump sound.]*

**Georgia:** Help me! I can not get out of here!

*[With the half-open cover, Baskerville runs and steps inside it from a noclipping above the lid, holding on the hole whilst he tries to grab himself upon Georgia.]*

**Baskerville:** Cassian?

**Georgia:** Why did you do this? Now we are stuck together!

*[Someone hard to identify was walking next to them.]*

**Baskerville:** Cassian? Please look at me! Cassian!

**Georgia:** Hey! Come back, plea-

*[The background shifts to [[level-0|Level 0]] and the film object falls. Heavy breathing sounds can be heard.]*

*[A buzzing sound thereupon echoes the entire final scene.]*

**Baskerville:** Georgia! Cassian!

*[heavy breathing sound.]*

**Baskerville:** Cassian..

*[heavy breathing sound.]*

**<END LOG>**





<details>
<summary>BackMail | You have One (1) new message!</summary>

**To:** moc.liamg|ellivreskablehcim#moc.liamg|ellivreskablehcim
**From:** moc.liamg|stcejorpinivla#moc.liamg|stcejorpinivla
**Subject:** (Automatic) Re:About the video "What is That?"

---

It’s no use. No one is actually going to believe you.
![[media/new-550/missing-550.png|missing-550]]

---

</details>




<details>
<summary>+ Open Footnotes</summary>



</details>

---

« [Level 549](https://backrooms-wiki.wikidot.com/level-549) | Level 550 | [Level 551](https://backrooms-wiki.wikidot.com/level-551) »

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[level-550|Level 550 - "Really Lost Media"]]" by Thales777, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[level-550|https://backrooms-wiki.wikidot.com/level-550]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/level-550">Level 550 - "Really Lost Media"</a>" by Thales777, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/level-550">https://backrooms-wiki.wikidot.com/level-550</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

> **Name:** Civil Courts Building, 1946
> **Author:** Missouri Historical Society
> **License:** CC BY 2.0
> **Source Link:** [https://www.flickr.com/photos/mohistory/3442714108/in/album-72157616313250730](https://www.flickr.com/photos/mohistory/3442714108/in/album-72157616313250730)

> **Name:** BackTube Home Page
> **Author:** Br Miller
> **License:** CC-BY-SA-3.0
> **Source Link:** ⁠[https://discord.com/channels/695664941247627274/1424197891089764402/1439134905773723808](https://discord.com/channels/695664941247627274/1424197891089764402/1439134905773723808)

> **Name:** Old paper2.jpg
> **Author:** Unknown Author
> **License:** Domain Public
> **Source Link:** [https://commons.wikimedia.org/wiki/File:Old_paper2.jpg](media/_external/commons.wikimedia.org/59708f4310-File-Old_paper2.jpg)

> **Name:** cassian.webp
> **Author:** thispersondoesnotexist.com
> **License:** Domain Public
> **Source Link:** [[media/new-550/cassian.webp|http://thales777.wikidot.com/local--files/new-550/cassian.webp]]

> **Name:** missing.png
> **Author:** Thales777
> **License:** CC-BY-SA-3.0
> **Source Link:** [[media/new-550/missing-550.png|https://thales777.wdfiles.com/local--files/new-550/missing-550]]
> **Additional Note:** This image was edited by me on Canva

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . Known in the Frontrooms.
[^2]: 2 . Lost Media is any type of media thought to no longer exists in any format or for which no copies can be located, partial or otherwise.
[^3]: 3 . BackTube is a video-sharing social media platform meant to mimic YouTube. It was created in 2023 by former Frontrooms developers following frustration that YouTube never got published by BackNET Explorer™ . The website quickly grew in popularity due to YouTube being well known.
[^4]: 4 . The individual was actually in the Backrooms.
[^5]: 5 . A creepypasta is a horror-related legend which has been shared around the Internet. The term creepypasta has since become a catch-all term for any horror content posted onto the Internet. These entries are often brief, user-generated, paranormal stories that are intended to frighten readers. The subjects of creepypasta vary widely and can include topics such as ghosts, cryptids, murder, suicide, zombies, aliens, rituals to summon supernatural entities, and haunted television shows and video game.

<details>
<summary>Credits & license</summary>

Info It was written by….. Thales777 ! hey Br Miller , thank you so much for making the screenshot for me! This article was a contribution to BackTube. Close

</details>

<details>
<summary>Source & license</summary>

‡ Licensing / Citation ‡ Hide Licensing / Citation Cite this page as: " Level 550 - "Really Lost Media" " by Thales777, from the Backrooms Wiki . Source: https://backrooms-wiki.wikidot.com/level-550 . Licensed under CC BY-SA-3.0 . _ + Embed citation as HTML - Embed citation as HTML "<a href="https://backrooms-wiki.wikidot.com/level-550">Level 550 - "Really Lost Media"</a>" by Thales777, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/level-550">https://backrooms-wiki.wikidot.com/level-550</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>. Name: Civil Courts Building, 1946 Author: Missouri Historical Society License: CC BY 2.0 Source Link: https://www.flickr.com/photos/mohistory/3442714108/in/album-72157616313250730 Name: BackTube Home Page Author: Br Miller License: CC-BY-SA-3.0 Source Link: ⁠ https://discord.com/channels/695664941247627274/1424197891089764402/1439134905773723808 Name: Old paper2.jpg Author: Unknown Author License: Domain Public Source Link: https://commons.wikimedia.org/wiki/File:Old_paper2.jpg Name: cassian.webp Author: thispersondoesnotexist.com License: Domain Public Source Link: http://thales777.wikidot.com/local--files/new-550/cassian.webp Name: missing.png Author: Thales777 License: CC-BY-SA-3.0 Source Link: https://thales777.wdfiles.com/local--files/new-550/missing-550 Additional Note: This image was edited by me on Canva For more information about on-wiki content, visit the Licensing Master List .

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/level-550)
