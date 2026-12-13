---
title: "User Flairs"
slug: "component:user-flairs"
source_url: "https://backrooms-wiki.wikidot.com/component:user-flairs"
type: "Meta"
wiki_tags: []
word_count: 736
aliases: ["User Flairs", "component:user-flairs"]
---

# User Flairs

> [!abstract] User Flairs
> **Type:** Meta
> 3 min read
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/component:user-flairs)

W A R N I N G
**PLEASE DO NOT TOUCH THIS PAGE WITHOUT STAFF PERMISSION.**

**This is a template page used internally by the Backrooms Wiki.**

---

### When adding / removing users from the CSS, PLEASE keep it in alphabetical order for each role!

- [BlueSignet](https://www.wikidot.com/user:info/bluesignet)
- [DivineAtlas](https://www.wikidot.com/user:info/divineatlas)
- [DrAkimoto](https://www.wikidot.com/user:info/drakimoto)
- [Praetor3005](https://www.wikidot.com/user:info/praetor3005)
- [r a t i f](https://www.wikidot.com/user:info/r-a-t-i-f)
- [Sinnamire](https://www.wikidot.com/user:info/sinnamire)
- [Abdallah Amr](https://www.wikidot.com/user:info/abdallah-amr)
- [Endrew1](https://www.wikidot.com/user:info/endrew1)
- [Mel-Raspberry](https://www.wikidot.com/user:info/mel-raspberry)
- [mudkipped](https://www.wikidot.com/user:info/mudkipped)
- *Natheniel Greyger* does not match any existing user name
- [PandaPeaPorg](https://www.wikidot.com/user:info/pandapeaporg)
- [pnn wepm](https://www.wikidot.com/user:info/pnn-wepm)
- [Positive123](https://www.wikidot.com/user:info/positive123)
- [Reondesu](https://www.wikidot.com/user:info/reondesu)
- [Spectre48](https://www.wikidot.com/user:info/spectre48)
- [ThatTwigMan](https://www.wikidot.com/user:info/thattwigman)
- [xizhenfrog](https://www.wikidot.com/user:info/xizhenfrog)
- [XTheLock_](https://www.wikidot.com/user:info/xthelock)
- [VivamusLudio](https://www.wikidot.com/user:info/vivamusludio)
- [YourWeirdPlant](https://www.wikidot.com/user:info/yourweirdplant)
- [C-Graph](https://www.wikidot.com/user:info/c-graph)
- [ForestIsWatching](https://www.wikidot.com/user:info/forestiswatching)
- [InspectingCritters](https://www.wikidot.com/user:info/inspectingcritters)
- [Sariastuff](https://www.wikidot.com/user:info/sariastuff)
- [SkullDoggery](https://www.wikidot.com/user:info/skulldoggery)
- [Sky3](https://www.wikidot.com/user:info/sky3)
- [Cpt_Foxxler](https://www.wikidot.com/user:info/cpt-foxxler)
- [Guy777](https://www.wikidot.com/user:info/guy777)
- [lemme](https://www.wikidot.com/user:info/lemme)
- [LisMatis](https://www.wikidot.com/user:info/lismatis)
- [MokapHorse](https://www.wikidot.com/user:info/mokaphorse)

```
/* Note because I'm an idiot and I guess some others might not realize as well, don't put capital letters or spaces in names in the flairs, otherwise it doesn't work (so like, Pnn Wepm would be pnn-wepm in the name url) */

:root {
   --link-admin: 3, 169, 244;
   --link-moderator: 221, 28, 94;
   --link-jstaff: 255, 152, 0;
   --link-greenlighter: 69, 189, 58;
   --link-langcustodian: 195, 5, 248;
}

.printuser a { --visited-link-color: var(--link-color); }
.printuser a::after {
    content: var(--after-content);
    height: var(--after-height);
    display: inline-block;
    width: var(--after-height);
    background: var(--after-background);
    background-size: 100%;
    margin-left: 2px;
}
.printuser.avatarhover a:first-of-type:after { display: none; }

span.printuser {
   margin-right: 0;
}

/* ADMIN FLAIRS */
.printuser a[href="https://www.wikidot.com/user:info/bluesignet"],
.printuser a[href="https://www.wikidot.com/user:info/divineatlas"],
.printuser a[href="https://www.wikidot.com/user:info/drakimoto"],
.printuser a[href="https://www.wikidot.com/user:info/praetor3005"],
.printuser a[href="https://www.wikidot.com/user:info/r-a-t-i-f"],
.printuser a[href="https://www.wikidot.com/user:info/sinnamire"] /* last: no comma */ {
    --link-color: var(--link-admin);
    --hover-link-color: var(--link-admin);
    --after-content: "";
    --after-height: 1em;
    --after-background: url("http://d3g0gp89917ko0.cloudfront.net/v--291054f06006/common--theme/base/images/karma/star.png");
}

/* MODERATOR FLAIRS */
.printuser a[href="https://www.wikidot.com/user:info/abdallah-amr"],
.printuser a[href="https://www.wikidot.com/user:info/endrew1"],
.printuser a[href="https://www.wikidot.com/user:info/mel-raspberry"],
.printuser a[href="https://www.wikidot.com/user:info/mudkipped"],
.printuser a[href="https://www.wikidot.com/user:info/natheniel-greyger"],
.printuser a[href="https://www.wikidot.com/user:info/pandapeaporg"],
.printuser a[href="https://www.wikidot.com/user:info/pnn-wepm"],
.printuser a[href="https://www.wikidot.com/user:info/positive123"],
.printuser a[href="https://www.wikidot.com/user:info/reondesu"],
.printuser a[href="https://www.wikidot.com/user:info/spectre48"],
.printuser a[href="https://www.wikidot.com/user:info/thattwigman"],
.printuser a[href="https://www.wikidot.com/user:info/xizhenfrog"],
.printuser a[href="https://www.wikidot.com/user:info/xthelock"],
.printuser a[href="https://www.wikidot.com/user:info/vivamusludio"],
.printuser a[href="https://www.wikidot.com/user:info/yourweirdplant"] /* last: no comma */ {
    --link-color: var(--link-moderator);
    --hover-link-color: var(--link-moderator);
    --after-content: "";
    --after-height: 1em;
    --after-background: url("http://d3g0gp89917ko0.cloudfront.net/v--291054f06006/common--theme/base/images/karma/star.png");
}

/* JSTAFF */
 /* last: no comma */ {
    --link-color: var(--link-jstaff);
    --hover-link-color: var(--link-jstaff);
    --after-content: "";
    --after-height: 1em;
    --after-background: url("http://d3g0gp89917ko0.cloudfront.net/v--291054f06006/common--theme/base/images/karma/star.png");
}

/* GREENLIGHTER FLAIRS */
.printuser a[href="https://www.wikidot.com/user:info/c-graph"],
.printuser a[href="https://www.wikidot.com/user:info/forestiswatching"],
.printuser a[href="https://www.wikidot.com/user:info/inspectingcritters"],
.printuser a[href="https://www.wikidot.com/user:info/sariastuff"],
.printuser a[href="https://www.wikidot.com/user:info/skulldoggery"],
.printuser a[href="https://www.wikidot.com/user:info/sky3"] /* last: no comma */ {
    --link-color: var(--link-greenlighter);
    --hover-link-color: var(--link-greenlighter);
    --after-content: "";
    --after-height: 1em;
    --after-background: url("https://backrooms-wiki.wikidot.com/local--files/component:user-flairs/clover");
}
/* LANGUAGE CUSTODIANS FLAIRS */
.printuser a[href="https://www.wikidot.com/user:info/cpt-foxxler"],
.printuser a[href="https://www.wikidot.com/user:info/guy777"],
.printuser a[href="https://www.wikidot.com/user:info/lemme"],
.printuser a[href="https://www.wikidot.com/user:info/lismatis"],
.printuser a[href="https://www.wikidot.com/user:info/mokaphorse"] /* last: no comma */ {
    --link-color: var(--link-langcustodian);
    --hover-link-color: var(--link-langcustodian);
    --after-content: "";
    --after-height: 1em;
    --after-background: url("https://backrooms-wiki.wikidot.com/local--files/component:user-flairs/int");
}
```

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/component:user-flairs)
