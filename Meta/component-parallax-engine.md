---
title: "Parallax Engine"
slug: "component:parallax-engine"
source_url: "https://backrooms-wiki.wikidot.com/component:parallax-engine"
type: "Meta"
wiki_tags: ["_no-ifs", "aesthetic-component", "component"]
rating: 5
word_count: 288
aliases: ["Parallax Engine", "component:parallax-engine"]
---

# Parallax Engine

> [!abstract] Parallax Engine
> **Type:** Meta · **Rating:** +5
> 1 min read
> **Tags:** `aesthetic-component` · `component`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/component:parallax-engine)

W A R N I N G
**PLEASE DO NOT TOUCH THIS PAGE WITHOUT STAFF PERMISSION.**

**This is a template page used internally by the Backrooms Wiki.**

---

## This is a parallax header engine for BASALT theme.

Skrollr lives again with this new method to add a bit of 3D space to your page banners! Intended for hub pages like contests or canons.

To create 3D parallax effects, this leverages BASALT's simple layout (in comparison to BHL) and CSS 3D transformations to add a banner to the top of the page that appears to have depth when you scroll… spooky…

### Usage

Check it! This is the syntax you need:

[[include :backrooms-wiki:component:parallax-engine]]

```
#container::before { /* mobile static banner image because the effect breaks on many phones */
 background-image: url(http://scutoidbox.wikidot.com/local--files/contest-hub-2024/final-slcon-mobile-banner.png);
}

@media only screen and (min-width: 1025px) {
    #container::before { /* furthest (scrolls slowest) */
     background: url(http://scutoidbox.wikidot.com/local--files/component:parallax-engine/slcon-sky.png);
     --translate: -22px;
     scale: 23;
    }

    #extrac-div-1 { /* back */
     background: url(http://scutoidbox.wikidot.com/local--files/component:parallax-engine/slcon-embassy.png);
     --translate: -18px;
     scale: 19;
    }

    #extrac-div-2 { /* middle */
     background: url(http://scutoidbox.wikidot.com/local--files/component:parallax-engine/slcon-step.png);
     --translate: -14px;
     scale: 15;
    }

    #extrac-div-3 { /* front */
     background: url(http://scutoidbox.wikidot.com/local--files/component:parallax-engine/slcon-redlightdistrict.png);
     --translate: -10px;
     scale: 11
    }

    #container::after { /* foreground (scrolls fastest) */
     background: url(http://scutoidbox.wikidot.com/local--files/component:parallax-engine/slcon-wanderer.png);
     --translate: -1px;
     scale: 2;
    }
}
```

The --translate value determines how far back it is; the more negative, the further! The scale value should be the --translate value, turned from a negative into a positive, plus one.

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/component:parallax-engine)
