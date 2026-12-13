---
title: "Enchanted Forest"
slug: "theme:enchanted-forest"
source_url: "https://backrooms-wiki.wikidot.com/theme:enchanted-forest"
type: "Meta"
wiki_tags: ["_licensebox tag", "_broken-sd", "aesthetic-theme", "theme"]
rating: 45
revision: 26
updated: "19 May 2026 17:23"
word_count: 2873
image: "media/theme-enchanted-forest/Twix.png"
aliases: ["Enchanted Forest", "theme:enchanted-forest"]
---

# Enchanted Forest

> [!abstract] Enchanted Forest
> **Type:** Meta · **Rating:** +45
> Updated 19 May 2026 · rev 26 · 13 min read
> **Tags:** `aesthetic-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:enchanted-forest)

|  |
| --- |
| FoldUnfold  Table of Contents  Lobster  Header  Header  Header  Header  Header  Header  Component Base:  How to Use the License Box  Step 1:  Step 1.5 (optional):  Step 2  Step 3 (optional):  Handling Derivatives  Derivatives in the Licensebox  Example  What if I didn't add anything?  This is the actual component, ignore it: |

--dull-accent
99, 138, 117

--dark-green
9, 35, 29

--vibrant-green
68, 150, 96

--bark-green
21, 60, 56

--link-green
48, 100, 76

--light-grey
130, 150, 130

To use this theme, type the following:

> [[include :backrooms-wiki:theme:enchanted-forest]]

![[media/theme-enchanted-forest/Twix.png]]

*My cat, his name is Twix :DDD*

Is it just me or is green + cyan combo just SO PRETTY?!?!?!?!?!?

The fonts used are as follows:

###### Lobster

Milonga
Fantasque Sans Mono

This is what a horizontal rule looks like! Wait…why is it different?

This is a special hr! type the following to put this in your article:

> [[div class="vine-hr"]]
> ----
> [[/div]]

## Header

### Header

#### Header

##### Header

###### Header

###### Header

<details>
<summary>Collapsible</summary>

:)))

</details>

Footnote[^1]
**Bold**
*Italic*
Underline
Strikethrough
Superscript
Subscript
Teletype

- Bulleted list

[Links that don’t exist](https://backrooms-wiki.wikidot.com/links-that-dont-exist)
[[level-1|Links that do exist!]]

And this is what a normal hr looks like!

---

> This is a blockquote! You can get this by typing “>” before your text.
> These
>
> > are
> >
> > > nesting
> > >
> > > > blockquotes

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

[[div class="styled-quote"]]

[[/div]]

[[div class="darkblock"]]

[[/div]]

[[div class="dark-styled-quote"]]

[[/div]]

[[div class="vibe-box"]]

[[/div]]

[[div class="dark-box"]]

[[/div]]

[[div class="light-grey-frame"]]

[[/div]]

[[div class="dark-grey-frame"]]

[[/div]]

[[div class="dull-grey-frame"]]

[[/div]]

[[div class="vineblock"]]

[[/div]]

*Note: You may have to re-edit the code for this div based on the length of your text.

Code:
.vineblock {
border: 35px solid transparent;
padding: 0.01rem 1rem;
border-image: url([[media/theme-test-preview-cakelord/vineblock_mods.png|http://backrooms-sandbox-2.wikidot.com/local--files/theme-test-preview-cakelord/vineblock_mods.png]]);
border-image-slice: 900 900 900 900; /*you will have to edit this for the repeat lengths*/
border-image-width: 20% 20% 20% 20%; /*you will have to edit this for the border width*/
border-image-outset: 0px 0px 0px 0px;
border-image-repeat: round;
}

Feel free to code your own div as well with the color scheme! Here's the base code:

> .div-name {
> color: rgb(var(variable)); /* Replace "variable" with the variable you want */
> background: rgba(var(variable), 0.5); /* Replace "variable" with the variable you want, and replace "0.5" with the opacity you want. */
> padding: 0.01rem 1rem; /* Standard length/width stuff, you will most likely not change this. */
> margin: 0.5rem 0; /* Standard length/width stuff, you will most likely not change this. */
> box-shadow: var(variable); /* Replace "variable" with the variable you want. */
> border: 4px rgb(var(variable)) solid; /* This is the border, replace "variable" with the variable you want, and you can replace "solid" with "ridge" to make it look like a frame! */
> }





| This is a table | And another section of the table |
| --- | --- |
| Look at how cool this looks! | Aren't I just amazing for coding this theme? :D |



<details>
<summary>Tab 1</summary>

Wooo this is what a tab looks like!

</details>
<details>
<summary>Tab 2</summary>

This is another tab!

</details>
<details>
<summary>This tab is really long for no apparent reason!</summary>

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

SURVIVAL DIFFICULTY:

Class 0


SURVIVAL DIFFICULTY:

Class 1


SURVIVAL DIFFICULTY:

Class 2


SURVIVAL DIFFICULTY:

Class 3


SURVIVAL DIFFICULTY:

Class 4


SURVIVAL DIFFICULTY:

Class 5


SURVIVAL DIFFICULTY:

Class unknown


SURVIVAL DIFFICULTY:

Class habitable


<details>
<summary>+ Theme Code</summary>

```
@import url('https://fonts.googleapis.com/css2?family=Lobster&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Milonga&display=swap');
@import url("https://backrooms-wiki.wikidot.com/component:fantasque-sans-mono/code/1");

:root {
   --wallpaper-mask: none;
   --theme-id: "enchanted-forest";
   --theme-name: "Enchanted Forest";

    /* Header */
    --logo-image: url("http://backrooms-wiki.wikidot.com/local--files/component:theme/logo.svg");
    --header-title: "The Backrooms";
    --header-subtitle: "An infinite expanse for infinite wonder";

   /* Fonts */

   --body-font: 'Milonga', serif;
   --header-font: 'Lobster', sans-serif;
   --title-font: 'Lobster', sans-serif;
   --mono-font: 'Fantasque Sans Mono', monospace;

font-family: 'Milonga', serif;
font-family: 'Lobster', sans-serif;
font-family: 'Fantasque Sans Moni', monospace;

 /* Colors */
   --white-monochrome: var(--white-accent);
   --pale-gray-monochrome: var(--light-green);
   --light-gray-monochrome: var(--dull-accent);
   --gray-monochrome: var(--bark-green);
   --black-monochrome: var(--dark-green);
   --bright-accent: var(--dull-accent);
   --medium-accent: var(--vibrant-green);
   --dark-accent: var(--dark-green);
   --pale-accent: var(--link-green);
   --visited-link-color: var(--bark-green);
   --alt-accent: var(--vibrant-green);
   --hover-link-color: var(--dull-accent);

 /* Variables */
  --light-green: 136, 185, 143;
  --dull-accent: 99, 138, 117;
  --dark-green: 9, 35, 29;
  --white-accent: 245, 255, 245;
  --vibrant-green: 68, 150, 96;
  --bark-green: 21, 60, 56;
  --link-green: 48, 100, 76;
  --light-grey: 130, 150, 130;

/* Swatches */

    --swatch-background: var(--light-green);
    --swatch-primary: var(--dark-green);
    --swatch-secondary-color: var(--dull-accent);

    --swatch-text-general: var(--dark-green);
    --swatch-important-text: var(--link-green);

    --swatch-menubg-color: var(--dull-accent);
    --swatch-menutxt-dark-color: var(--white-accent);
    --swatch-menutxt-general-color: var(--dark-green);
    --swatch-border-color: var(--dull-accent);
    --footnotes-footer-bg-color: var(--white-accent);

    --swatch-headerh1-color: var(--white-accent);
    --swatch-headerh2-color: var(--white-accent);
    --swatch-topmenu-border-color: var(--light-green);
    --swatch-topmenu-bg-color: var(--dark-green);

}

/* Tabview + Footnotes */
#main-content {
    --tabs-hover-bg: var(--vibrant-green);
    --tabs-selected-bg: var(--dark-green);
    --tabs-selected-outline: var(--vibrant-green);
    --tabs-bottom-border-color: var(--bark-green);
    --footnotes-footer-colorbar-color: var(--bark-green);
    --footnotes-footer-title-bg-color: var(--dark-green);
}

/* Scrollbar */
html, body {
    color: rgb(var(--swatch-text-general));
    font-variant-ligatures: none;
    scrollbar-color: rgb(99, 138, 117) rgb(9, 35, 29);
    margin: 0;
    padding: 0;
}

/* Banner */
#skrollr-body {
    height: 11rem;
    width: 100vw;
    background: url(http://backrooms-wiki.wikidot.com/local--files/theme:enchanted-forest/Forest1) top center repeat-x;
background-size: 100%;
}

#container {
   background-size: 30rem 37rem;h
   background-attachment: scroll;
}

@media only screen and (max-width:1366px){

#skrollr-body {
    height: 11rem;
    width: 100vw;
    background: url(http://backrooms-wiki.wikidot.com/local--files/theme:enchanted-forest/Forest1) top center repeat-x;
background-size: 115%;

}

}

@media only screen and (max-width:1000px){

#skrollr-body {
    height: 11rem;
    width: 100vw;
    background: url(http://backrooms-wiki.wikidot.com/local--files/theme:enchanted-forest/Forest1) top center repeat-x;
background-size: 310%;

}

}
/* Top Bar */
#top-bar {
  --dropdown-bg-color: var(--light-green);
}

/* Divs */
.styled-quote {
    border-left: solid 6px rgb(var(--bark-green));
}

.darkblock {
   background: rgb(0, 0, 0);
}

.dark-styled-quote {
    background: rgb(0, 0, 0);
    border-left: solid 6px rgb(var(--bark-green));
}

/* Custom Divs */
.vibe-box {
    color: rgb(var(--dark-green));
    background: rgba(var(--vibrant-green), 0.5);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0;
    box-shadow: var(--dull-accent);
    border: 4px rgb(var(--bark-green)) solid;
}

.dark-box {
    color: rgb(var(--light-green));
    background: rgba(var(--dark-green));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0;
    box-shadow: var(--dull-accent);
    border: 4px rgb(var(--bark-green)) solid;
}

.light-grey-frame {
    color: rgb(var(--dark-green));
    background: rgba(var(--white-accent));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0;
    box-shadow: var(--dull-accent);
    border: 0.8rem rgb(var(--light-grey)) ridge;
}

.dark-grey-frame {
    color: rgb(var(--white-accent));
    background: rgba(var(--dark-green));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0;
    box-shadow: var(--dull-accent);
    border: 0.8rem rgb(var(--light-grey)) ridge;
}

.dull-grey-frame {
    color: rgb(var(--dark-green));
    background: rgba(var(--dull-accent));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0;
    box-shadow: var(--dull-accent);
    border: 0.8rem rgb(var(--light-grey)) ridge;
}

.vineblock {
    border: 35px solid transparent;
    padding: 0.01rem 1rem;
    border-image: url(http://backrooms-sandbox-2.wikidot.com/local--files/theme-test-preview-cakelord/vineblock_mods.png);
    /* border-image-repeat: round; */
    border-image-slice: 700 700 700 700;
    border-image-width: 10% 10% 10% 10%;
    border-image-outset: 0px 0px 0px 0px;
    border-image-repeat: round;
}
}
@media only screen and (max-width:1366px){
.vineblock {
    border: 35px solid transparent;
    padding: 0.01rem 1rem;
    border-image: url(http://backrooms-sandbox-2.wikidot.com/local--files/theme-test-preview-cakelord/vineblock_mods.png);
    /* border-image-repeat: round; */
    border-image-slice: 900 900 900 900;
    border-image-width: 20% 20% 20% 20%;
    border-image-outset: 0px 0px 0px 0px;
    border-image-repeat: round;
}

}

@media only screen and (max-width:1000px){
.vineblock {
    border: 35px solid transparent;
    padding: 0.01rem 1rem;
    border-image: url(http://backrooms-sandbox-2.wikidot.com/local--files/theme-test-preview-cakelord/vineblock_mods.png);
    /* border-image-repeat: round; */
    border-image-slice: 900 900 900 900;
    border-image-width: 20% 20% 20% 20%;
    border-image-outset: 0px 0px 0px 0px;
    border-image-repeat: round;
}

}
/* Horizontal Rule */
hr{
border-top: 4px double rgb(var(--dull-accent));
text-align: center;
background-color: rgba(var(—dull-accent));
}

.vine-hr{
margin: 0 0 50px 0;
}

.vine-hr hr {
height: 42px;
border: none !important;
}

.vine-hr hr::after {
content: " ";
display: block;
background: url(http://backrooms-sandbox-2.wikidot.com/local--files/theme-test-preview-cakelord/Untitled355_20240206160835-export.png) no-repeat top;
height: 42px;
background-size: 100%;
background-position: bottom;
}
/* SD Classes! */
.sd-container {
   --sd-border: 59, 59, 59;
   --sd-bullets: 59, 49, 59;
   --sd-symbol: 255, 255, 255;
   --sd-text: 255, 255, 255;
}

/* License Box Color */
#page-content .licensebox .collapsible-block-link {
  color: var(--dark-green);
}
```

</details>

[[iftags +component]]

> This component is from the [SCP Wiki](https://scpwiki.com), and was uploaded there by [CityToast](https://www.wikidot.com/user:info/citytoast). It is licensed under [CC-BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/). It has been modified for this wiki by [scutoid studios](https://www.wikidot.com/user:info/scutoid-studios).

The license box is an easy way for people to know how to credit you as well as an easy way to properly source images. License boxes are a requirement for all pages on the wiki.

### Component Base:

[[include :backrooms-wiki:component:license-box]]
=====
> **Filename: (Optional)**
> **Name:**
> **Author:**
> **License:**
> **Source Link:**
> **Derivative of:** (If applicable)
> **Additional Notes:** (Optional)

> **Filename: (Optional)**
> **Name:**
> **Author:**
> **License:**
> **Source Link:**
> **Derivative of:** (If applicable)
> **Additional Notes:** (Optional)
=====
[[include :backrooms-wiki:component:license-box-end]]

## How to Use the License Box

### **Step 1:**

At the bottom of the page, below the wikiwalk footer, put this piece of code:

[[include :backrooms-wiki:component:license-box]]
=====
=====
[[include :backrooms-wiki:component:license-box-end]]

If you have footnotes, add [[footnoteblock]] above the licensebox code like so:

[[footnoteblock]]
----
[[include :backrooms-wiki:component:license-box]]
=====
=====
[[include :backrooms-wiki:component:license-box-end]]

### **Step 1.5 (optional):**

If you have images or other forms of media, put this block of code between the equal signs:

> **Filename: (Optional)**
> **Name:**
> **Author:**
> **License:**
> **Source Link:**
> **Derivative of:** (If applicable)
> **Additional Notes:** (Optional)

If you have more than one piece of media, you'll do this multiple times.

These are *required* in the license box.

- **"Name"** is the title of the media.
- **"Author"** is whoever created it. If you made it, put your wikidot username.
- **"License"** is the license it's under. Put it *exactly* as it says. If it says CC BY SA 2.0, then put CC BY SA 2.0.
- **"Source Link"** is where you found it. If you created it, put the URL of the page it's on.

These are *optional* in the license box.

- **"Filename"** is the title of the file as you named it when uploaded on the wikidot, if you used a different name than the source name
- **"Derivative of"** If you Photoshopped a variety of images to create a new image or did something similar, you would list them all here.
- **"Additional Notes"** If you cropped an image or edited it somehow, you would list those changes here.

You can also use this handy box-ify-er to make the process simpler:

[Embedded media](https://backrooms-wiki.wikidot.com/theme:enchanted-forest/html/c854b78065c3c6c6682c389ada4031de9dcb3a73-5425082661675625539)


*Notes*:

- Once put all together, it should look like the component base.
- You cannot use some modules, including CSS, HTML, and listpages, inside the license section. You also cannot use collapsibles or tables.
- If your footnotes are appearing after the license section, remember to add [[footnoteblock]] above the license template.
- Do not copy or move the ===== elements. Only have one pair, and place that pair below and above the includes.

![[media/component-license-box/guide1.png|Comparison between two licenceboxes with licenses given for two images. The first has a blank space separating the two with a green tick next to it and the word "right". The second has five equals separating the two with a red x next to it and the word "wrong".]]


### **Step 2**

Add the [_licensebox tag](https://backrooms-wiki.wikidot.com/system:page-tags/tag/_licensebox) to the page.

### **Step 3 (optional):**

You can change various aspects of the default message of the component with a few parameters! These are the customizable features:

- **author=** This allows you to change the name of the author that appears. This is great for co-written pages or translations. This defaults to the person who created the page.
- **license=** This allows you to change the license of the page if need be. Note that this can only be changed to variants of the CC BY-SA License. This defaults to 3.0.
- **url=** This allows you to change the url that appears in the message if this page is a derivative of another page. Once again, very useful for translations. This defaults to the page link.
- **origin=** This is the first part of changing where the message says where the page originates. Again, useful for translations or derivatives of other works. This defaults to “Backrooms Wiki”.
- **origin-link=** This is the second part of the where the message says where the page originates. This defaults to a link to our site’s homepage.

[[include :backrooms-wiki:component:license-box
|author=Text here
|license=Text here
|url=Text here
|origin=Text here
|origin-link=Text here
]]

## Handling Derivatives

An image becomes a derivative once you **add something** to the original.

- This can range from adding a black square on a face to collages of multiples images.

If you image is a derivative, **you must license your image, not the original**. This means putting the name of the editor and the License they want to put.

Keep in mind that if the image license has the "SA" ("sharealike") denomination (such as in CC-BY-SA-3.0), it means you should license the derivative with the same license as the original

### Derivatives in the Licensebox

>**Name:** Name of the wikidot file (optional)
>**Name:** Name of the derivative file
> **Author:** Name of the person who made the derivative
> **License:** Same license as the original in the case of a SA licensed image
> **Source Link:** Source of the derivative, often the wiki file link
> **Derivative of:** [link of the original Title of the Original] by Author of the original licensed under License of the original
> **Additional Notes:** (Optional)

If there are multiple original images used in the derivative, separate each with a comma.

#### Example

![[media/derivatives/Capture%20d%E2%80%99%C3%A9cran%202026-05-23%20172301.png|Comparison between two images, the left being the original and the right being the derivative containing the M.E.G. logo on the door and pc]]

*Original image on the left and derivative image on the right.*

In this case, the image **on the right** is being licensed, with the information of the image of the left, and the image added to it, in the **derivative of** section.

> **Name:** Balpha Auditorium
> **Author:** [Light_Nate](https://www.wikidot.com/user:info/light-nate)
> **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)
> **Source Link:** [https://www.flickr.com/photos/niftyniall/12748036163/](https://www.flickr.com/photos/niftyniall/12748036163/)
> **Derivative of:** [Synergy-2 81-717 interior - computer room (3)](media/_external/commons.wikimedia.org/588eead5c0-File-Synergy-2_81-717_interior_-_computer_room_(3).jpg) by Xenotron licensed under [CC 0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.en), [[theme-meg|M.E.G. Logo]] by Kosef licensed under [CC-BY-SA-3.0](http://creativecommons.org/licenses/by-sa/3.0/)

## What if I didn't add anything?

**Image modifications**, such as changing the color hue, blurring the image, cropping it… are different than derivative images. These changes are listed under **Additional notes** And the original image has to be the one licensed, as it is not a remix.

![[media/derivatives/Capture%20d%E2%80%99%C3%A9cran%202026-05-25%20212028.png|Comparison between two images, the left being the original and the right being the edited version with blue hue.]]

*Original image on the left and edited image on the right.*

In this case, the image **on the left** is being licensed, with an additional notes line containing the nature of the changes and who did it.

> **Name:** Hotel corridor - Couloir hotel
> **Author:** mkepto
> **License:** CC BY-SA 2.0
> **Source Link:** [https://openverse.org/image/d5397b0c-ccc4-431e-b18d-7809432f196a?q=hotel+corridor&p=16](https://openverse.org/image/d5397b0c-ccc4-431e-b18d-7809432f196a?q=hotel+corridor&p=16)
> **Additional Notes:** Color edited by [Praetor3005](https://www.wikidot.com/user:info/praetor3005) on Photomosh

---

### This is the actual component, ignore it:

[[/iftags]]

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[theme-enchanted-forest|Enchanted Forest]]" by ReyDay, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[theme-enchanted-forest|https://backrooms-wiki.wikidot.com/theme:enchanted-forest]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

[[iftags +component]]

> Colmod was originally created by [Boyu12](https://www.wikidot.com/user:info/boyu12) and is licensed under CC BY-SA 3.0
>
> The following pages make up the Colmod component
>
> - [[component-coltop|Coltop]]
> - [[component-coltop-deep|Coltop Deep]]
> - [[component-colbottom|Colbottom]]
> - [[component-colbottom-deep|Colbottom Deep]]
> - [[component-colstyle|Colstyle]]

[[/iftags]]

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/theme:enchanted-forest">Enchanted Forest</a>" by ReyDay, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/theme:enchanted-forest">https://backrooms-wiki.wikidot.com/theme:enchanted-forest</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

  [[iftags +component]]

  > Colmod was originally created by [Boyu12](https://www.wikidot.com/user:info/boyu12) and is licensed under CC BY-SA 3.0
  > The following pages make up the Colmod component
  >
  > - [[component-coltop|Coltop]]
  > - [[component-coltop-deep|Coltop Deep]]
  > - [[component-colbottom|Colbottom]]
  > - [[component-colbottom-deep|Colbottom Deep]]
  > - [[component-colstyle|Colstyle]]

  [[/iftags]]

---

> **Name:** Green Fantasy Forest (edited by [ReyDay](https://www.wikidot.com/user:info/reyday))
> **Author:** N/A
> **License:** Public Domain
> **Source:** [https://pngtree.com/freebackground/fantasy-forest-green-background_308886.html](https://pngtree.com/freebackground/fantasy-forest-green-background_308886.html)

> **Name:** Picture of Twix
> **Author:** [ReyDay](https://www.wikidot.com/user:info/reyday)(me)
> **License:** CC-BY-SA 3.0
> **Source:** My phone camera

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . weeeee

<details>
<summary>Credits & license</summary>

Info This theme was made by ReyDay . Credit to the themes Pomona(by ghostchibi ) and To Wish Upon A Dream(by MC_Crafter_24_7 ), I used these themes to help with certain aspects of the code. Pomona I used for the divs and TWUAD I used for the SD classes. also HUGE thanks to cakelord114514 for helping me figure out the code for the horizontal rule and a few other things, could not have done this without them. This was techlit by MyrandFox Close

</details>

<details>
<summary>Source & license</summary>

[[iftags +component]] This component is from the SCP Wiki , and was uploaded there by CityToast . It is licensed under CC-BY-SA 3.0 . It has been modified for this wiki by scutoid studios . The license box is an easy way for people to know how to credit you as well as an easy way to properly source images. License boxes are a requirement for all pages on the wiki. Component Base: [[include :backrooms-wiki:component:license-box]] ===== > **Filename: (Optional)** > **Name:** > **Author:** > **License:** > **Source Link:** > **Derivative of:** (If applicable) > **Additional Notes:** (Optional) > **Filename: (Optional)** > **Name:** > **Author:** > **License:** > **Source Link:** > **Derivative of:** (If applicable) > **Additional Notes:** (Optional) ===== [[include :backrooms-wiki:component:license-box-end]] How to Use the License Box Step 1: At the bottom of the page, below the wikiwalk footer, put this piece of code: [[include :backrooms-wiki:component:license-box]] ===== ===== [[include :backrooms-wiki:component:license-box-end]] If you have footnotes, add [[footnoteblock]] above the licensebox code like so: [[footnoteblock]] ---- [[include :backrooms-wiki:component:license-box]] ===== ===== [[include :backrooms-wiki:component:license-box-end]] Step 1.5 (optional): If you have images or other forms of media, put this block of code between the equal signs: > **Filename: (Optional)** > **Name:** > **Author:** > **License:** > **Source Link:** > **Derivative of:** (If applicable) > **Additional Notes:** (Optional) If you have more than one piece of media, you'll do this multiple times. These are required in the license box. "Name" is the title of the media. "Author" is whoever created it. If you made it, put your wikidot username. "License" is the license it's under. Put it exactly as it says. If it says CC BY SA 2.0, then put CC BY SA 2.0. "Source Link" is where you found it. If you created it, put the URL of the page it's on. These are optional in the license box. "Filename" is the title of the file as you named it when uploaded on the wikidot, if you used a different name than the source name "Derivative of" If you Photoshopped a variety of images to create a new image or did something similar, you would list them all here. "Additional Notes" If you cropped an image or edited it somehow, you would list those changes here. You can also use this handy box-ify-er to make the process simpler: Notes : Once put all together, it should look like the component bas

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:enchanted-forest)
