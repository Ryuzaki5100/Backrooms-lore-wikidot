---
title: "Xilevelclass"
slug: "component:xilevelclass"
source_url: "https://backrooms-wiki.wikidot.com/component:xilevelclass"
type: "Meta"
wiki_tags: ["class-component", "component"]
rating: 12
word_count: 925
image: "media/component-xilevelclass/ice_cream.png"
aliases: ["Xilevelclass", "component:xilevelclass"]
---

# Xilevelclass

> [!abstract] Xilevelclass
> **Type:** Meta · **Rating:** +12
> 4 min read
> **Tags:** `class-component` · `component`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/component:xilevelclass)

W A R N I N G
**PLEASE DO NOT TOUCH THIS PAGE WITHOUT STAFF PERMISSION.**

**This is a template page used internally by the Backrooms Wiki.**

---



### XiLevelClass

This is a newer alternate system for assigning survival difficulty classes to levels. You can use it as the banner for your level pages to show how dangerous the level is.

You rate the various dangers of the level, and the ratings will be shown in the banner alongside an overall survival class.

Special thanks to [scutoid studios](http://www.wikidot.com/user:info/scutoid-studios) who created the original [[component-nulevelclass|Nulevelclass]]. XiLevelClass is an updated version of NuLevelClass, and you can see the changes made from NuLevelClass in the collapsible below.

<details>
<summary>+ Show Changes</summary>

1. Added the ability to rate the scarcity of food and water in a particular level. This is a key aspect of a level's survivability, but it was not included in the previous template.
2. Changed how the overall survival class is calculated. The method of taking the average of all of the risks used previously had some shortcomings[^1].
3. There are now faint grey bars to show how many difficulty bars had not been filled in. This should make the difficulty bars easier to read and make them more visually appealing.
4. Removed level number from the banner. This was to make room for the resources rating, and including the level's number is redundant as it is in the page's tile.

</details>

> [!danger] Survival Difficulty
> **Survival Difficulty**

[[include :backrooms-wiki:component:xilevelclass
res=3
|ext=4
|env=5
|ent=2
]]

## How to use it

You rate four aspects of the level's danger from 0-5. The higher the number, the worse the danger is.


Also known as resource scarcity, this is how rare edible food and drinkable water are in a particular level. What the different numbers mean is as follows:

- 0 - Food is Plentiful
- 1 - Food is Common
- 2 - Food is Uncommon
- 3 - Food is Scarce
- 4 - Water, but No Food
- 5 - No Drinkable Fluids


How difficult it is to find an exit to the level. What the different numbers mean is as follows:

- 0 - Guaranteed Exit
- 1 - Easy to Exit
- 2 - Somewhat Difficult to Exit
- 3 - Difficult to Exit
- 4 - Very Difficult to Exit
- 5 - Dead End


How dangerous the level's environment is. This can include low or high temperatures, crumbling buildings, radiation or toxins, drowning risks, falls from heights, and exits leading to dangerous levels that can be easily entered accidentally, among others. What the different numbers mean is as follows:

- 0 - No Environmental Risks
- 1 - Low Environmental Risk
- 2 - Some Environmental Risks
- 3 - High Environmental Risk
- 4 - Extreme Environmental Risk
- 5 - Deadzone


The level of danger posed by hostile entities. This can include monsters, harmful plants, deadly microorganisms, and dangerous robots. What the different numbers mean is as follows:

- 0 - No Hostile Entities
- 1 - Minimal Hostile Presence
- 2 - Some Hostile Presence
- 3 - Major Hostile Presence
- 4 - Extreme Hostile Presence
- 5 - Hostile Infestation

## Overall Survivability

The overall survival class number is calculated **automatically for you** by using the below formula:

(1)

\begin{align} Hazard\,Survivability\,Rating = \\ \frac{(Entity\,Rating + Environmental\,Rating) \times (1+0.125\times Exit\,Rating)}{3} \\ \\ Starvation\,\&\,Thirst\,Survivability\,Rating = \\ \frac{Resource\,Rating\times Exit\,Rating}{4} \\ \end{align}

The survival difficulty class is the maximum of the Hazard Survivability Rating and the Starvation & Thirst Survivability Rating rounded to the nearest whole number.

## Class Customisation

If you want to change the overall survival class to something different than what the formula outputs, you set customclass=1 and then set parameter 'classtext' to your custom class name. The number of difficulty bars can be changed with linesnum set to the number of lines.

#### Example

[[include :backrooms-wiki:component:xilevelclass
res=1
|ext=3
|env=2
|ent=0
|customclass=1
|classtext=3E
|linesnum=3
]]

> [!danger] Survival Difficulty
> **Survival Difficulty**

If the class name is too long to fit, you can change the font size by setting the parameter 'fntsz' to the size of the font.

#### Example

[[include :backrooms-wiki:component:xilevelclass
res=1
|ext=1
|env=1
|ent=1
|customclass=1
|classtext=Habitable
|fntsz=1.1rem
]]

> [!danger] Survival Difficulty
> **Survival Difficulty**

If you do not want the overall survival difficulty class at all, you can set the parameter 'noclass' equal to zero.

[[include :backrooms-wiki:component:xilevelclass
res=5
|ext=5
|env=4
|ent=5
|noclass=1
]]

> [!danger] Survival Difficulty
> **Survival Difficulty**

## Extremely Customised Classes

An example of how to make an entirely custom class is:

[[include :backrooms-wiki:component:xilevelclass
|customline=1
|linecolor=255, 252, 229
|res=3
|customres=1
|restext=Only Food is Ice Cream
|rescolor=147, 110, 76
|resimg=url("[[media/component-xilevelclass/ice_cream.png|https://backrooms-wiki.wdfiles.com/local--files/component%3Axilevelclass/ice_cream.png]]")
|ent=5
|customent=1
|enttext=I Scream
|entcolor=255, 165, 182
|entimg=url("[[media/component-xilevelclass/eye_cream.png|https://backrooms-wiki.wdfiles.com/local--files/component%3Axilevelclass/eye_cream.png]]")
|ext=3
|customext=1
|exttext=Ice Cream is Everywhere
|extcolor=255, 165, 182
|extimg=url("[[media/component-xilevelclass/ice_cream.png|https://backrooms-wiki.wdfiles.com/local--files/component%3Axilevelclass/ice_cream.png]]")
|env=1
|customenv=1
|envtext=It is Cold
|envcolor=147, 110, 76
|envimg=url("[[media/component-xilevelclass/ice_cream.png|https://backrooms-wiki.wdfiles.com/local--files/component%3Axilevelclass/ice_cream.png]]")
|customclass=1
|classtext=Two Scoops
|fntsz=1rem
|linesnum=2
|nograybars=1
]]

> [!danger] Survival Difficulty
> **Survival Difficulty**

**Create however many SD classes you like!**

<details>
<summary>‡ Licensing / Citation</summary>

> "XiLevelClass" by [Br Miller](http://www.wikidot.com/user:info/br-miller), from the Backrooms Wiki. Source: [https://backrooms-wiki.wikidot.com/xilevelclass](https://backrooms-wiki.wikidot.com/xilevelclass). Licensed under CC-BY-SA-3.0.

The template and this page were very closely based off:

> **Name:** NuLevelClass
> **Author:** [scutoid studios](http://www.wikidot.com/user:info/scutoid-studios)
> **License:** CC BY-SA 3.0
> **Link:** [[component-nulevelclass|https://backrooms-wiki.wikidot.com/component:nulevelclass]]

</details>

### Footnotes

[^1]: 1 . For example, the Red Rooms would be given a survival difficulty class of 3 with the old calculation method despite the fact that death is almost guaranteed upon entering that level, and Level 15 would be a survival difficulty class of 2 despite it being entirely safe. The difficulty of exiting a level on its own is not dangerous, but if the level contains other dangers, then being stuck in the level for longer results in more time being exposed to those dangers.

<details>
<summary>Credits & license</summary>

Info Xilevelclass by Br Miller . Closely based off Nulevelclass by scutoid studios . Idea to include grey bars from halo3rodent . Special thanks to ReyDay for techlighting this page and scutoid studios for critiquing this. Close

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/component:xilevelclass)
