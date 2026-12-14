---
title: "Church of the Veiled Theme"
slug: "theme:cotv"
source_url: "https://backrooms-wiki.wikidot.com/theme:cotv"
type: "Meta"
wiki_tags: ["_licensebox tag", "goi-theme", "theme"]
rating: 17
revision: 4
updated: "02 Nov 2026 15:54"
word_count: 3071
image: "media/theme-cotv-temp/s-l300.png"
aliases: ["Church of the Veiled Theme", "theme:cotv"]
---

# Church of the Veiled Theme

> [!abstract] Church of the Veiled Theme
> **Type:** Meta · **Rating:** +17
> Updated 02 Nov 2026 · rev 4 · 14 min read
> **Tags:** `goi-theme` · `theme`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/theme:cotv)

This theme was created by [Positive123](https://www.wikidot.com/user:info/positive123), based on the [[theme-super-liminal|Super Liminal]] theme by [Ambersight](https://www.wikidot.com/user:info/ambersight) and taking inspiration from [[object-57|Object 57]] by [Priyanshsoni](https://www.wikidot.com/user:info/priyanshsoni) and the [Proto-Cotv theme](http://backrooms-sandbox-2.wikidot.com/snowy) by [s n o w y](https://www.wikidot.com/user:info/s-n-o-w-y).

To import this theme to your page, put the following text anywhere inside it:

[[include :backrooms-wiki:theme:cotv]]

The UI font is Tenor Sans.
The Title font is Playfair Display SC.
The Body font is Tenor Sans.
The monospace font is Alegreya Sans.

## Examples

![[media/theme-cotv-temp/s-l300.png|A logo of the Church of the Veiled]]

*Logo*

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
> > Nested blockquotes[^1]

| This is a | table |
| --- | --- |
| You should know | how to make these |
| already | |

> [!quote] Excerpt
> [[div class="lightblock"]]
>
> [[/div]]

[[div class="borderblock"]]

[[/div]]

[[div class="logoblock"]]

[[/div]]

[[div class="paperblock"]]

[[/div]]

[[div class="fancy-borderblock"]]

[[/div]]

[[div class="fancy-logoblock"]]

[[/div]]

Normal text.
**Bolded text.**
*Italicized text.*
Underlined text.
Cut text.
Mono text.
superscript
subscript
[[level-0|Alive Link]]
[Dead Link](https://backrooms-wiki.wikidot.com/dead-link)

<details>
<summary>+ Theme Code</summary>

```
/* CHURCH OF THE VEILED THEME */
/* Design by Positive123, 2026 */
/* Based on Super Liminal theme by Ambersight*/
/* Code by Positive123*/

/* Fantasque Sans Mono Font */
@import url('https://fontlibrary.org/face/fantasque-sans-mono');

/* Public Sans Font */
@import url('https://fonts.googleapis.com/css2?family=Mate+SC&display=swap');

@import url('https://fonts.googleapis.com/css2?family=Tenor+Sans&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@500&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display+SC&display=swap');

:root {

   --theme-base: "super-liminal";
   --theme-id: "cotv";
   --theme-name: "Church of the Veiled Theme";

    /* Basic Colors */
    --background-color: 0, 0, 0;
    --text-color: 255, 255, 255;

    /* Deco Colors */
    --light-color-1: var(--background-color);
    --light-color-2: 0, 0, 0;
    --dark-color-1: 250, 250, 250;
    --dark-color-2: 250, 250, 250;
    --dark-color-3: 250, 250, 250;
    --dark-color-4: 250, 250, 250;

    /* Special Colors */
    --warning-color: 193, 44, 50;
    --accept-color: 20, 169, 32;
    --neutral-color: 193, 147, 44;
    --warning-text-color: var(--light-color-2);
    --accept-text-color: var(--warning-text-color);
    --neutral-text-color: var(--warning-text-color);

    /* Link Colors */
    --link-color: 218, 23, 64;
    --hover-link-color: 204, 67, 94;
    --visited-link-color: 214, 79, 107;
    --newpage-color: 221, 102, 17;

    /* Select Colors */
    --selected-background-color: 67, 98, 197;
    --selected-text-color: 253, 253, 253;

    /* Scrollbar Colors */
    --scrollbar-color: var(--dark-color-1), 0.75;
    --scrollbar-background-color: var(--dark-color-1), 0.15;

    /* Note Colors */
    --note-background-color: 255, 242, 114;
    --note-text-color: 24, 27, 27;
    --note-border-color: 24, 27, 27, 0.5;

    /* Header Colors */
    --header-background-bottom: var(--background-color);
    --header-background-top: var(--background-color), 0.9;
    --header-background-image: linear-gradient(to top, rgba(var(--header-background-bottom)) var(--topbar-height), rgba(var(--header-background-top)) 100%);
    --header-extra-background-image: radial-gradient(circle, rgba(var(--background-color)) 50%, transparent 0);
    --header-text-color: var(--text-color);
    --header-text-shadow-color: var(--general-shadow-color);

    /* Topbar Colors */
    --topbar-text-color: var(--dark-color-1);
    --topbar-hover-text-color: var(--topbar-text-color);
    --topbar-background-color: 0, 0, 0, 0;
    --topbar-hover-background-color: var(--light-color-4);
    --topbar-hover-border-color: var(--light-color-2), 0.5;
    --topbar-drop-text-color: var(--dark-color-1);
    --topbar-drop-hover-text-color: var(--general-medium-text-color);
    --topbar-drop-background-color: var(--light-color-4), 0.93;
    --topbar-drop-hover-background-color: var(--general-medium-background-color);
    --topbar-drop-border-color: var(--text-color);
    --topbar-drop-border-width: calc(4rem / 45);
    --topbar-drop-shadow-color: var(--general-shadow-color), 0.5;

    /* Sidebar Colors */
    --sidebar-handle-text-color: var(--dark-color-1);
    --sidebar-handle-background-color: 0, 0, 0;
    --sidebar-background-color: 0, 0, 0;
    --sidebar-media-background-color: 0, 0, 0;
    --sidebar-media-icon-color: var(--dark-color-1);
    --sidebar-title-background-color: 0, 0, 0;
    --sidebar-title-text-color: var(--dark-color-1);
    --sidebar-title-shadow-color: 250, 250, 250, 0.15;
    --sidebar-text-color: var(--text-color);
    --sidebar-hover-text-color: var(--sidebar-text-color);
    --sidebar-border-color: var(--dark-color-1);
    --sidebar-hover-background-color: var(--text-color), 0.15;

    /* Image Block Colors */
    --imageblock-caption-background-color: 0, 0, 0;
    --imageblock-caption-text-color: var(--dark-color-1);
    --imageblock-shadow-color: 0, 0, 0, 0;
    --imageblock-border-color: var(--dark-color-1);

    /* Tabview Colors */
    --tabview-border-color: var(--dark-color-1);
    --tabview-button-background-color: 0, 0, 0;
    --tabview-button-text-color: var(--dark-color-1);
    --tabview-content-background-color: 0, 0, 0;
    --tabview-content-text-color: var(--dark-color-1);

    /* Table Colors */
    --table-border-color: 240, 240, 240;
    --table-header-background-color: var(--dark-color-1);
    --table-header-text-color: 0, 0, 0;
    --table-background-color: var(--background-color);
    --table-text-color: var(--text-color);

    /* Blockquote Colors */
    --blockquote-background-color: var(--background-color);
    --blockquote-text-color: var(--text-color);
    --blockquote-shadow-color: 0, 0, 0, 0;
    --blockquote-border-color: var(--text-color);

    /* Footnote Block Colors*/
    --footnote-block-background-color: 0, 0, 0, 0.18;
    --footnote-block-text-color: 255, 255 ,255;
    --footnote-block-border-color: var(--text-color);

    /* Edit Area Colors */
    --edit-area-background-color: 0, 0, 0;
    --edit-area-textarea-background-color: 0, 0, 0;
    --edit-area-info-background-color: var(--dark-color-1);
    --edit-area-textarea-border-color: var(--dark-color-1);
    --edit-area-button-background-color: var(--dark-color-1);

    /* Action Colors */
    --hovertip-border-color: 0, 0, 0;
    --action-area-border-color: 0, 0, 0;
    --action-area-subtext-color: 255, 255, 255;
    --action-area-info-background-color: 0, 0, 0;
    --action-area-info-text-color: 0, 0, 0;

    /* Popups Colors */
    --popup-fader-color: var(--general-shadow-color), 0.65;
    --popup-background-color: 0, 0, 0;
    --popup-text-color: 255, 255, 255;
    --popup-title-background-color: 0, 0, 0;
    --popup-title-text-color: 255, 255, 255;
    --popup-border-color: 255, 255, 255;
    --popup-button-text-color: 255, 255, 255;
    --popup-button-background-color: 0, 0, 0;
    --popup-hover-button-text-color: var(--general-hover-button-text-color);
    --popup-hover-button-background-color: var(--general-hover-button-background-color);
    --popup-tip-color: 255, 255, 255;
    --popup-loading-color: 255, 255, 255;

    /* The 4 */
    --lightblock-background-color: 250,250,250;
    --lightblock-text-color: 0,0,0;
    --darkblock-background-color: 46,46,46;
    --darkblock-text-color: 255,255,255;
    --styled-quote-background-color: 255,255,255;
    --styled-quote-text-color: 0,0,0;
    --styled-quote-border-color: 46,46,46;
    --dark-styled-quote-background-color: 46,46,46;
    --dark-styled-quote-text-color: var(--text-color);
    --dark-styled-quote-border-color: 255,255,255;

    /* Header Vs */
    --logo-image: url("https://positive123.wdfiles.com/local--files/theme%3Acotv-temp/s-l300.png");
    --header-title: "";
    --header-subtitle: "Welcome, human.";

    /* Typefaces */
    --body-font: 'Tenor Sans', sans-serif;
    --UI-font: 'Tenor Sans', sans-serif;
    --title-font: 'Playfair Display SC', serif;
    --mono-font: 'Alegreya Sans', sans-serif;
}

#header h2 span::before {
    background-size: auto 9rem;
}

    /* Blocks*/

.logoblock {
    padding: 0.01rem 1rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
    color:rgb(255, 255, 255);
    margin: 0.5rem 0 0.5rem 0.25rem;
    display: block;
    position: relative;
    background-color: rgb(0,0,0);
     border: solid 0.3rem rgb(255,255,255);
}

.logoblock::after {
    content: "";
    float: center;
    border: solid 2px #0000;
    background: url(https://positive123.wdfiles.com/local--files/theme%3Acotv-temp/s-l300.png) center/25% no-repeat;
    opacity: 0.25;
    top: 0;
    left: 0;
    bottom: 0;
    right: 0;
    position: absolute;
    z-index: 1;
    pointer-events: none;
    }

.borderblock {
    background-color:rgb(0,0,0);
    color:rgb(255, 255, 255);
    padding: 0.01rem 1rem;
    margin: 0.5rem 0 0.5rem 0.25rem;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
    border: solid 0.3rem rgb(255,255,255);
 }

.paperblock{
width: auto;
color:rgb(0,0,0);
padding: 0.01rem 1rem;
margin: 0.5rem 0 0.5rem 0.25rem;
background: url(https://positive123.wdfiles.com/local--files/theme%3Acotv-tempv1/Vintage_paper_texture_-_Flickr_-_pinkorchid_too_%28Sandra%29.jpg) repeat center;
text-shadow: 1px 1px 1px rgba(0,0,0,.25);
box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.fancy-borderblock {
    color: rgb(255,255,255);
    background: rgba(var(--background-color));
    padding: 0.01rem 1rem;
    margin: 0.5rem 0;
    box-shadow: 0 0.2rem 0.3rem rgba(250,250,250,.25);
    border: 0.8rem rgb(204,204,204) ridge;
}

.fancy-logoblock {
    padding: 0.01rem 1rem;
    color:rgb(255, 255, 255);
    margin: 0.5rem 0;
    box-shadow: 0 0.2rem 0.3rem rgba(250,250,250,.25);
    border: 0.8rem rgb(204,204,204) ridge;
    display: block;
    position: relative;
    background-color: rgb(var(--background-color));
}

.fancy-logoblock::after {
    content: "";
    float: center;
    border: solid 2px #0000;
    background: url(https://positive123.wdfiles.com/local--files/theme%3Acotv-temp/s-l300.png) center/25% no-repeat;
    opacity: 0.25;
    top: 0;
    left: 0;
    bottom: 0;
    right: 0;
    position: absolute;
    z-index: 1;
    pointer-events: none;
}

.hl-main,
.hl-main pre,
.hl-main span,
.hl-code,
.hl-identifier,
.hl-var,
.hl-reserved,
.hl-number,
.hl-string,
.hl-special,
.hl-brackets {
color: rgb(var(--text-color));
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

[Embedded media](https://backrooms-wiki.wikidot.com/theme:cotv/html/c854b78065c3c6c6682c389ada4031de9dcb3a73-18620247521076944055)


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

> "[[theme-cotv|Church of the Veiled Theme]]" by Positive123, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[theme-cotv|https://backrooms-wiki.wikidot.com/theme:cotv]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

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

  "<a href="https://backrooms-wiki.wikidot.com/theme:cotv">Church of the Veiled Theme</a>" by Positive123, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/theme:cotv">https://backrooms-wiki.wikidot.com/theme:cotv</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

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

> **Name:** File:Vintage paper texture - Flickr - pinkorchid too (Sandra).jpg
> **Author:** pinkorchid_too (Sandra)
> **License:** CC BY-SA 2.0
> **Source Link:** [Flickr](https://www.flickr.com/photos/artfullife/6030107724/)

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . And here's a footnote!

<details>
<summary>Credits & license</summary>

Info Made by Positive123 Inspiration from Object 57 by Priyanshsoni and Proto-Cotv theme by s n o w y Code tips from exotichive and scutoid studios Critiqued by VivamusLudio Techlit by VivamusLudio Close

</details>

<details>
<summary>Source & license</summary>

[[iftags +component]] This component is from the SCP Wiki , and was uploaded there by CityToast . It is licensed under CC-BY-SA 3.0 . It has been modified for this wiki by scutoid studios . The license box is an easy way for people to know how to credit you as well as an easy way to properly source images. License boxes are a requirement for all pages on the wiki. Component Base: [[include :backrooms-wiki:component:license-box]] ===== > **Filename: (Optional)** > **Name:** > **Author:** > **License:** > **Source Link:** > **Derivative of:** (If applicable) > **Additional Notes:** (Optional) > **Filename: (Optional)** > **Name:** > **Author:** > **License:** > **Source Link:** > **Derivative of:** (If applicable) > **Additional Notes:** (Optional) ===== [[include :backrooms-wiki:component:license-box-end]] How to Use the License Box Step 1: At the bottom of the page, below the wikiwalk footer, put this piece of code: [[include :backrooms-wiki:component:license-box]] ===== ===== [[include :backrooms-wiki:component:license-box-end]] If you have footnotes, add [[footnoteblock]] above the licensebox code like so: [[footnoteblock]] ---- [[include :backrooms-wiki:component:license-box]] ===== ===== [[include :backrooms-wiki:component:license-box-end]] Step 1.5 (optional): If you have images or other forms of media, put this block of code between the equal signs: > **Filename: (Optional)** > **Name:** > **Author:** > **License:** > **Source Link:** > **Derivative of:** (If applicable) > **Additional Notes:** (Optional) If you have more than one piece of media, you'll do this multiple times. These are required in the license box. "Name" is the title of the media. "Author" is whoever created it. If you made it, put your wikidot username. "License" is the license it's under. Put it exactly as it says. If it says CC BY SA 2.0, then put CC BY SA 2.0. "Source Link" is where you found it. If you created it, put the URL of the page it's on. These are optional in the license box. "Filename" is the title of the file as you named it when uploaded on the wikidot, if you used a different name than the source name "Derivative of" If you Photoshopped a variety of images to create a new image or did something similar, you would list them all here. "Additional Notes" If you cropped an image or edited it somehow, you would list those changes here. You can also use this handy box-ify-er to make the process simpler: Notes : Once put all together, it should look like the component bas

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/theme:cotv)
