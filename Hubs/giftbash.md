---
title: "GiftBash: The Secret Santa Mini-Event!"
slug: "giftbash"
source_url: "https://backrooms-wiki.wikidot.com/giftbash"
type: "Hubs"
wiki_tags: ["_cc", "_licensebox", "hub"]
rating: 15
revision: 13
updated: "12 Dec 2026 05:41"
word_count: 3565
aliases: ["GiftBash: The Secret Santa Mini-Event!", "giftbash"]
---

# GiftBash: The Secret Santa Mini-Event!

> [!abstract] GiftBash: The Secret Santa Mini-Event!
> **Type:** Hub · **Rating:** +15
> Updated 12 Dec 2026 · rev 13 · 16 min read
> **Tags:** `hub`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/giftbash)

<details>
<summary>+ Show code</summary>

```
@import url(https://backrooms-wiki.wdfiles.com/local--code/component%3Apatch/1);

@keyframes tab-disappear {
  0% { max-height: 9999rem; }
  1% { max-height: 100vh; }
  100% { max-height: 0; }
}
@keyframes tab-appear {
  0% { max-height: 0; }
  99% { max-height: 100vh; }
  100% { max-height: 9999rem; }
}

.yui-navset .yui-content > div {
  padding: 0.25em 0.5em;
  display: block;
  top: 0;
  overflow: hidden;
  transform-origin: 0 0;
}

#page-content .yui-navset .yui-content > div > * {
  transform-origin: 0 0;
}

#page-content .yui-navset .yui-content > div[style*="none"] {
  display: block !important;
  flex: 0;
  max-height: 0;
  padding: 0 0.5em;
  border-width: 0;
  transition: padding 0s linear 0.5s,
        border-width 0s linear 0.5s,
        flex 0.5s cubic-bezier(.0,1.27,.0,.89) 0s;
  animation: tab-disappear 0.5s ease-in-out 0s 1 both;
}

#page-content .yui-navset .yui-content > div[style*="block"] {
  display: block !important;
  flex: 1;
  max-height: 9999rem;
  transition: padding 0s linear 0.5s,
        border-width 0s linear 0.5s,
        flex 0.5s cubic-bezier(.99,.0,.99,.0) 0.5s;
  animation: tab-appear 0.5s ease-in-out 0.5s 1 both;
}

.color{
min-height:100px;
}

:root {
   --theme-base: "black-highlighter";
   --theme-id: "frost";
   --theme-name: "Frost Theme";

   --theme-base: "black-highlighter";
   --logo-image: url("");
   --header-title: "The Backrooms";
   --header-subtitle: "Deeply cold";

    --swatch-headerh1-color: var(--white-monochrome);
    --swatch-headerh2-color: var(--white-monochrome);

   --white-monochrome: 242, 242, 242;
   --pale-gray-monochrome: 220, 236, 242;
   --light-gray-monochrome: 172, 202, 242;
   --dark-gray-monochrome: 63, 94, 136;
   --gray-monochrome: 41, 73, 166;
   --dark-accent: 22, 45, 115;
   --bright-accent: 173, 192, 217;
   --medium-accent: 10, 93, 166;
   --black-monochrome: 34, 47, 64;
   --pale-accent: 60, 84, 115;

   --swatch-topmenu-border-color: var(--bright-accent);

   --link-color: var(--medium-accent);
   --hover-link-color: var(--dark-accent);
   --visited-link-color: 13, 65, 174;
   --newpage-color: 88, 101, 166;

   --gradient-header: linear-gradient(to top,
      rgba(var(--bright-accent),0) 0%,
      rgba(var(--gray-monochrome),.4) 5rem
   ),linear-gradient(to top left,
      rgba(var(--bright-accent),0) 0%,
      rgba(var(--gray-monochrome),.6) 100%
   );

}

.color{
min-height:90px;
}

::selection {   color: rgb(var(--white-monochrome));   background:rgb(var(--pale-accent)); }

span.printuser {
 color:
rgb(0,0,0)
}

#skrollr-body {
   background-image:
    radial-gradient(circle, rgba(var(--light-gray-monochrome),.2) 50%, transparent 0);
}

div.top-bar>ul>li>ul>li>a{
   transition: color 0.3s ease-out;
   -webkit-transition: color 0.3s ease-out;
}

body::after {
    content: "";
    background-image: url("https://dogefs.s3.ladydaily.com/~/source/unsplash/photo-1548097160-627fd636ee56?ixlib=rb-1.2.1&ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&auto=format&fit=crop&w=1470&q=80");
    background-size: cover;
    position: fixed;
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
    opacity: 0.15;
    z-index: -1;
   -webkit-filter: blur(10px);
    filter: blur(10px);
}

body{
    background-color: rgba(var(--bright-accent));
}

div#extrac-div-1::after {
       content: "";
    position:fixed;
    top:var(--final-header-height-on-desktop);
    width:100%;
    height:calc(100% - var(--final-header-height-on-desktop));
    background-image: linear-gradient(to bottom,
      rgba(var(--bright-accent)) 0%,
      rgba(var(--pale-gray-monochrome)) 25%,
      rgba(var(--white-monochrome)) 100%
   );
    background-size: auto 100%;
    background-repeat: repeat;
    opacity: 1;
    z-index: -3;
}

#main-content a {
   transition: all 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out; /* Safari */
}

.scp-image-block .scp-image-caption {
    color: rgb(var(--black-monochrome));
    background-color: rgb(var(--dark-accent));
    border-color: rgb(var(--dark-accent));
}

#container {
   background-image: none
}

#side-bar .side-block div a img {
filter: grayscale(0%);
}

div#page-options-bottom-2 > a, div#page-options-bottom > a {
   border-radius: 0em;
   -moz-border-radius: 0em;
   border: none;
}

div#page-options-bottom-2 > a:active, div#page-options-bottom-2 > a:hover, div#page-options-bottom > a:active, div#page-options-bottom > a:hover {
   border: none;
}

hr {
border-color:rgb(var(--pale-accent));
}

table.wiki-content-table td,
table.wiki-content-table th,
table.wiki-content-table tr {
  border: .2rem solid rgb(var(--gray-monochrome)) !important;
  background-color:rgb(var(--bright-accent))!important;
}

table.wiki-content-table th {
  color:rgb(var(--black-monochrome))!important;
  background-color:rgb(var(--pale-gray-monochrome))!important;
}

blockquote,
.blockquote,
div.blockquote,
[class*="blockquote"] {
    border: 2px double rgba(var(--pale-accent));
    background-color:rgb(var(--pale-gray-monochrome));
    color: var(--white-monochrome);
    margin: 1em 46px;
    padding: 0 1em;
}

.styled-quote {
   background-color:rgb(var(--pale-gray-monochrome));
   border-left: 0.5rem solid rgba(var(--pale-accent));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.dark-styled-quote {
   background-color:rgb(var(--pale-accent));
   border-left: 0.5rem solid rgb(var(--pale-gray-monochrome));
   color:rgb(var(--white-monochrome));
   box-shadow: 0.2rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.lightblock {
   background-color:rgb(var(--pale-gray-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.darkblock {
   background-color:rgb(var(--pale-accent));
   color:rgb(var(--white-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0.25rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.darkblock a,.dark-styled-quote a,.dark-titleblock a,.titlebox a{
   color:rgb(var(--pale-gray-monochrome));
}

.titleblock {
   background-color: rgb(var(--pale-gray-monochrome));
   padding: 0.5rem 1rem 0.10rem;
   margin: 1.5rem 0rem 0.5rem 0rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
   border: solid rgb(var(--pale-accent)) 2px;
}

.dark-titlebox{
  position: relative;
  top: -1.6rem;
  background-color: rgb(var(--pale-gray-monochrome));
  color: rgb(var(--black-monochrome));
  padding: 0.25rem 1rem;
  line-height: 0.1rem;
}

.dark-titleblock {
   background-color:rgb(var(--pale-accent));
   color:rgb(var(--white-monochrome));
   padding: 0.5rem 1rem 0.10rem;
   margin: 1.5rem 0rem 0.5rem 0rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
   border: solid rgb(var(--pale-accent)) 2px;
}

.titlebox{
  position: relative;
  top: -1.6rem;
  background-color: rgb(var(--pale-accent));
  color: rgb(var(--white-monochrome));
  padding: 0.25rem 1rem;
  line-height: 0.1rem;
}

.glassblock {
   background-image: linear-gradient(-30deg,
      rgba(var(--medium-accent),.8) -80%,
      rgba(var(--white-monochrome),.4) 100%);
   border: solid rgb(var(--pale-accent)) 2px;
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.hoverblock{
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   transition: all 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out;
   transform: translateY(0em);
}

.hoverblock:hover,.hoverblock:focus{
 box-shadow: 0px 4px 20px 0 rgba(var(--medium-accent), .25);
 background-color: rgba(var(--light-gray-monochrome),.1);
 transform: translateY(-.3em);
}

.light-hoverblock{
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   transition: all 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out; /* Safari */
   transform: translateY(0em);
}

.light-hoverblock:hover,.light-hoverblock:focus{
   background-color: rgb(var(--pale-gray-monochrome));
   box-shadow: 0px 4px 20px 0 rgba(var(--medium-accent), .25);
   transform: translateY(-.3em);
}

.dark-hoverblock{
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   transition: all 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out; /* Safari */
   transform: translateY(0em);
}

.dark-hoverblock:hover,.dark-hoverblock:focus{
   background-color: rgb(var(--pale-accent));
   color: rgb(var(--white-monochrome));
   box-shadow: 0px 4px 20px 0 rgba(var(--medium-accent), .25);
   transform: translateY(-.3em);
}

.transparent-hoverblock{
   color:transparent;
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   transition: all 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out; /* Safari */
   transform: translateY(0em);
}

.transparent-hoverblock:hover,.transparent-hoverblock:focus{
   color: rgb(var(--black-monochrome));
   box-shadow: 0px 4px 20px 0 rgba(var(--medium-accent), .25);
   transform: translateY(-.3em);
}

.white-hoverblock{
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   transition: box-shadow 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out;
   transform: translateY(0em);
}

.white-hoverblock:hover,.white-hoverblock:focus{
 box-shadow: 0px 4px 20px 0 rgba(var(--white-monochrome), .25);
   background-color: rgb(var(--white-monochrome));
   transform: translateY(-.3em);
}

.inset-hoverblock{
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0rem;
   transition: box-shadow 0.3s ease-out;
   -webkit-transition: all 0.3s ease-out;
   transform: translateY(0em);
}

.inset-hoverblock:hover,.hoverblock:focus{
 box-shadow: inset 0px 4px 20px 0 rgba(var(--bright-accent), .25);
    background-color: rgb(var(--pale-accent));
   color: rgb(var(--white-monochrome));
   transform: translateY(.3em);
}

#main-content .page-tags span a:not([href^="/system:page-tags/tag/_"]), #main-content .page-tags span a:visited:not([href^="/system:page-tags/tag/_"]) {
    --link-color: var(--dark-accent);
}

.interwiki1 {

    background: rgb(var(--light-gray-monochrome));
    margin: 10px 15px;
    padding: 10px;
    border: none;
    border-radius: 10px;
    box-shadow: 0 2px 6px rgba(0,0,102,.5);
    box-sizing: border-box;
    /*width: 15em;*/
    width: calc(var(--base-font-size*0.93333*19));

}

.interwiki1_title {

    color: rgb(var(--black-monochrome));
    border-bottom: solid 1px rgb(var(--black-monochrome));
    padding-left: 15px;
    margin-top: 10px;
    margin-bottom: 5px;
    font-size: 8pt;
    font-weight: bold;

}

.interwiki1_entry {

    position: relative;
    margin: 2px 0;

}

.interwiki1_entry p::before {

    content: "■";
    font-size: 9px;
    color: rgb(var(--black-monochrome));
    position: relative;
    margin: 0 7px 0 5px;
    bottom: 3px;

}

.interwiki1_entry a, .interwiki1_entry a:visited {

    font-weight: bold;
    color: rgb(var(--black-monochrome));
    text-decoration: none;
    background: transparent;

}

.interwiki1_entry a:hover {
    color: rgb(var(--black-monochrome));
    background-color: transparent;
    text-decoration: underline;

}
```

</details>

|  |
| --- |
| FoldUnfold  Table of Contents  What is GiftBash?  What is a “Mini-Event?”  How to Register  Participants:  TheOverSoul  Chomix4  Yesserning  LiminalDoctor  office guy  penutbuteraples  BitterVault  exotichive  AndromedaObserver |

### *What is GiftBash?*

---

GiftBash is **NOT** a competition, just a friendly, optional “mini-event.” Rather than an award for winning, contributors will be assigned a gift from another user for joining, and may possibly receive more depending on how generous people feel!

The premise is essentially identical to "Secret Santa," where everyone is randomly assigned someone else to gift a page dedicated to their interests! You are *NOT* supposed to tell the person you are writing a gift for, as the surprise is meant to be revealed on or after Christmas Day as the page-gifts are posted!

It is important to note that GiftBash is *not staff-run*; instead, [TheOverSoul](https://www.wikidot.com/user:info/theoversoul), [Chomix4](https://www.wikidot.com/user:info/chomix4), and [MilkmanLovesSeals](https://www.wikidot.com/user:info/milkmanlovesseals) are running it to spread Christmas joy to each jolly soul in the Backrooms wikidot we can! As a result, typical competition proceedings will differ in the following ways:

- First-time authors will still need to go through ideas forum, getting *two* idea greenlights, the sandbox greenlighting process getting *three* pieces of substantial crit.[^1]
- The entire event will run for less than a month in duration.
- Pages can still be deleted if below the threshold before the event ends
- Any potential rule breaks have a chance to not be dealt with in a timely manner is none of the 3 in charge have power to take proper action.
- Some questions, concerns, or support needed may be delayed as the three event managers lack diverse time zones. (2 USA, 1 EU)

### *What is a “Mini-Event?”*

---

An event that is both smaller and quicker than your typical event. There will be less time to prep, but also submissions and participating pages are encouraged to be “short and sweet” rather than long and extensive. Any length of writing is allowed, of course! However, complexity and length are *not* the ultimate goal, especially since the goal of GiftBash is meant to lift other people up, not to beat them and win.

As a mini-event, the entire duration will last less than a month, with a week to register and the rest of the month to plan/write. The schedule is as follows:

> Dec. 5th-11th: Sign-up period
> Dec. 12th-23rd: Writing period
> Dec. 24th - New Years *Day*: Posting period!

### *How to Register*

---

In the comment section below this post, you’ll follow the template provided below and be added to a list to be randomly assigned a giftee and gifter via Wikidot PM at the end of the sign-up period.

> **Username(s):** [[wikidot-username]] / @discord-username
>
> **Favorite Things:** List some things you love to give people ideas!
>
> **Favorite Genres:** What genres or themes are your favorite to see on the wikidot?
>
> **Favorite Backrooms Content:** Got a GOI you adore? A tag you love, levels you want to see, or canons you want gifted to? Say them here!

After linking your gift below to the person you’re assigned, you will be free to write further gifts for anyone you wish!

*Please note: Do **not** write gifts for the event that are not dedicated to people who did not register for the event.*

### *Participants:*

---

Once posted for the person to discover, you'll link your page by placing it in the box below the recipient's name!

---

##### [TheOverSoul](https://www.wikidot.com/user:info/theoversoul)

> No gifts yet!

---

##### [Chomix4](https://www.wikidot.com/user:info/chomix4)

> No gifts yet!

---

##### [Yesserning](https://www.wikidot.com/user:info/yesserning)

> No gifts yet!

---

##### [LiminalDoctor](https://www.wikidot.com/user:info/liminaldoctor)

> No gifts yet!

---

##### [office guy](https://www.wikidot.com/user:info/office-guy)

> No gifts yet!

---

##### [penutbuteraples](https://www.wikidot.com/user:info/penutbuteraples)

> No gifts yet!

---

##### [BitterVault](https://www.wikidot.com/user:info/bittervault)

> No gifts yet!

---

##### [exotichive](https://www.wikidot.com/user:info/exotichive)

> No gifts yet!

---

##### [AndromedaObserver](https://www.wikidot.com/user:info/andromedaobserver)

> No gifts yet!

Register here!

Show Comments

Hide All Comments
Unfold All
Fold All

Fold

First! Hehe

[TheOverSoul](https://www.wikidot.com/user:info/theoversoul) 04 Dec 2026 19:38

**Username(s):** [TheOverSoul](https://www.wikidot.com/user:info/theoversoul) / @Psychozoia

**Favorite Things:** I am a HUGE fan of anything Cola-related, and an obsessive enjoyer of the Fallout video game series. I’m a pretty huge fan of transcendentalist ideals, and anti-imperialist sentiments :D Deep essays are like my #1 favorite thing to read, and I am an avid cat-lover.

**Favorite Genres:** I’ve gotta say Surrealism is one of my favorites. Absolutely adore very esoteric surrealist pages. Things that may have a little horror, a little angst, or deep philosophical meanings are fantastic too!

**Favorite Backrooms Content:** I’ve got to say it: Forteanism. I LOVE the Forteans… because I made them. I would love to see other people’s interpretations and expansions upon the group and their lore! Beyond that, essays are a given, but so are hub levels, which I find are a delight to read. Levels that are sort of labyrinth-like are also a huge plus for me; I love ‘em. Finally, object-like entities, similar to [[entity-100|Exotichive’s Entity 100]]

Last edited on 04 Dec 2026 19:39
by [TheOverSoul](https://www.wikidot.com/user:info/theoversoul)
Show more

**Reply**
Options

Unfold
First! Hehe by [TheOverSoul](https://www.wikidot.com/user:info/theoversoul), 04 Dec 2026 19:38

Fold

Re: First! Hehe

[Chomix4](https://www.wikidot.com/user:info/chomix4) 04 Dec 2026 19:58

holy Wall of text

**Reply**
Options

Unfold
Re: First! Hehe by [Chomix4](https://www.wikidot.com/user:info/chomix4), 04 Dec 2026 19:58

Fold

ueuioeioeoieiup

[Chomix4](https://www.wikidot.com/user:info/chomix4) 04 Dec 2026 19:58

Username(s): Chomix4 / @chomix4

Favorite Things: Jokes and horror and chomiks

Favorite Genres: Hmmm horror

Favorite Backrooms Content: I love the chomik and Quinoa dude, also i like fun narratives and stuff

**Reply**
Options

Unfold
ueuioeioeoieiup by [Chomix4](https://www.wikidot.com/user:info/chomix4), 04 Dec 2026 19:58

Fold

[Yesserning](https://www.wikidot.com/user:info/yesserning) 06 Dec 2026 03:47

Username(s): [[yesserning]] / @yesserning

Favorite Things: an interlinking story, uhhh mostly anything not clinical (or if it is not too dragged out)

Favorite Genres: absurdism, also quite frankly anything lol I read a lot. I dig coherence ig.

Favorite Backrooms Content: uhh I'd say I wrote because I'm lame but I'm not so perhaps more mystery stuff like L151 or Entity 179 those typa stuff. I dig godhand too

Last edited on 06 Dec 2026 03:49
by [Yesserning](https://www.wikidot.com/user:info/yesserning)
Show more

**Reply**
Options

Unfold
 by [Yesserning](https://www.wikidot.com/user:info/yesserning), 06 Dec 2026 03:47

Fold

Umadol ☆ Friendship!

[LiminalDoctor](https://www.wikidot.com/user:info/liminaldoctor) 07 Dec 2026 01:23

Username(s): [LiminalDoctor](https://www.wikidot.com/user:info/liminaldoctor) / @liminaldoctor

Favorite Things: I love cats! Big Cats, small cats, strange cats, I love them all! I like it when media forces me to think about deep themes afterwards. It makes me feel smart :). Angels are really fucking cool. Also, transformation (physical and metaphorical).

Favorite Genres: Horror. Any horror but I love the visually fucked up stuff especially.

Favorite Backrooms Content: I like Level 249 :D

**Reply**
Options

Unfold
Umadol ☆ Friendship! by [LiminalDoctor](https://www.wikidot.com/user:info/liminaldoctor), 07 Dec 2026 01:23

Fold

[office guy](https://www.wikidot.com/user:info/office-guy) 08 Dec 2026 06:58

~~~~< Username(s): [[office guy]] / @narwhal0073

Favorite Things: I like other seasons that are not summer since summer is the only season in southeast asia !

Favorite Genres: format screw!

Favorite Backrooms Content: can someone add the tag “officeguy”

**Reply**
Options

Unfold
 by [office guy](https://www.wikidot.com/user:info/office-guy), 08 Dec 2026 06:58

Fold

i love penut buter

[penutbuteraples](https://www.wikidot.com/user:info/penutbuteraples) 09 Dec 2026 03:34

Username(s): [[penutbuteraples]] / @ryic24

Favorite Things: I mean, there are a lot of things I like, but if I have to give coherent writing material in my list, I enjoy photography/film, relatable characters, and languages, so do what you will.

Favorite Genres: As office guy (hopefully right above me) says, format screws are really cool, so please do that. If you need more information, pages either under 500 words or over 10,000 words are also a fun challenge (to both write and read) because what's a story without the concept? In terms of "genre" genre, I like psych and physical horror. Good luck.

Favorite Backrooms Content: Anything liminal Backrooms I love, so not exactly any specific canons or anything, but I would like to see something to do with Backrooms Travel Agency if you wanna do something related to that. (Least favorite GOI/hot take: SCA)

Last edited on 09 Dec 2026 03:36
by [penutbuteraples](https://www.wikidot.com/user:info/penutbuteraples)
Show more

**Reply**
Options

Unfold
i love penut buter by [penutbuteraples](https://www.wikidot.com/user:info/penutbuteraples), 09 Dec 2026 03:34

Fold

Vault wants christmas

[BitterVault](https://www.wikidot.com/user:info/bittervault) 09 Dec 2026 10:38

Username(s): BitterVault / blood_centricord

Favorite Things: Format Screws, Need to eat those for christmas. Maybe writing something more abstract but also personal and suchs. CANON CROSSING!!!

Favorite Genres: Toxic relationships… I have pref for toxic yaoi though

Favorite Backrooms Content: #eidolon #terrorhotel #anamnesis #simulation

**Reply**
Options

Unfold
Vault wants christmas by [BitterVault](https://www.wikidot.com/user:info/bittervault), 09 Dec 2026 10:38

Fold

[exotichive](https://www.wikidot.com/user:info/exotichive) 09 Dec 2026 12:11

Username(s): exotichive / @65daysofshutter

Favorite Things: i love seeing authors go out of their comfort zone and actually take some creative risks to produce something experimental, new, and different

Favorite Genres: surrealism, existentialism, theology, artsy stuff whatever

Favorite Backrooms Content: faux-clinical pages where its written in mostly clinical tone but then occassionally slip in like oddly specific, kind of poetic prose. and also pages where everything (storytelling, worldbuilding, etc.) is told through subtlety and/or implication without directly telling the reader whats going on. great example of both would be [[level-580|level 580]]

---

exotichive

**Reply**
Options

Unfold
 by [exotichive](https://www.wikidot.com/user:info/exotichive), 09 Dec 2026 12:11

Fold

ouch

[TheOverSoul](https://www.wikidot.com/user:info/theoversoul) 09 Dec 2026 16:34

Currently tweaking over the fact that this little itty bitty page has fewer upvotes than some of my other work x_x

(Anyway, go read [[level-176|Canaan's Canyons]] RIGHT NOW)

**Reply**
Options

Unfold
ouch by [TheOverSoul](https://www.wikidot.com/user:info/theoversoul), 09 Dec 2026 16:34

Fold

Gifts Woo!

[AndromedaObserver](https://www.wikidot.com/user:info/andromedaobserver) 12 Dec 2026 02:02

Username: [AndromedaObserver](https://www.wikidot.com/user:info/andromedaobserver) / @andromeda_observer

Favourite Things: I like seeing authors introduce seemingly simple concepts and then explore the consequences of what they made to extreme levels of depth. I also loves maths and physics so if you put that in your page I *will* nerd out about it.

Favourite Genres: Sci fi, cosmic horror, wordlbuildy stuff

Favourite Backrooms Content: There's honestly so many to choose. Anything that makes the Backrooms feel *alive* I really like; things that give you the feeling that it's a whole other world that has some strange logic to it, just not any logic we'd recognise. [[entity-37|Entity 37]], [[object-100|Object 100]] and [[level-8|Level 8]] are all pretty cool and good examples of that.

**Reply**
Options

Unfold
Gifts Woo! by [AndromedaObserver](https://www.wikidot.com/user:info/andromedaobserver), 12 Dec 2026 02:02

Add a New Comment

Permanent Link
Edit
Delete

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[giftbash|GiftBash: The Secret Santa Mini-Event!]]" by TheOverSoul, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[giftbash|https://backrooms-wiki.wikidot.com/giftbash]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/giftbash">GiftBash: The Secret Santa Mini-Event!</a>" by TheOverSoul, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/giftbash">https://backrooms-wiki.wikidot.com/giftbash</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . As each user helping run the event is a critic, we will be more than glad to help speed the process along, and TheOverSoul is capable and happy to give greenlights!

<details>
<summary>Source & license</summary>

‡ Licensing / Citation ‡ Hide Licensing / Citation Cite this page as: " GiftBash: The Secret Santa Mini-Event! " by TheOverSoul, from the Backrooms Wiki . Source: https://backrooms-wiki.wikidot.com/giftbash . Licensed under CC BY-SA-3.0 . _ + Embed citation as HTML - Embed citation as HTML "<a href="https://backrooms-wiki.wikidot.com/giftbash">GiftBash: The Secret Santa Mini-Event!</a>" by TheOverSoul, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/giftbash">https://backrooms-wiki.wikidot.com/giftbash</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>. For more information about on-wiki content, visit the Licensing Master List .

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/giftbash)
