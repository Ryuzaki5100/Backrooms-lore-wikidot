---
title: "Level 106 2"
slug: "fragment:level-106-2"
source_url: "https://backrooms-wiki.wikidot.com/fragment:level-106-2"
type: "Meta"
wiki_tags: []
revision: 3
updated: "06 Sep 2026 20:09"
word_count: 15016
aliases: ["Level 106 2", "fragment:level-106-2"]
---

# Level 106 2

> [!abstract] Level 106 2
> **Type:** Meta
> Updated 06 Sep 2026 · rev 3 · 68 min read
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/fragment:level-106-2)

```
:root {
   --black: 245, 245, 245;
   --white: 0, 0, 0;
   --m: 53, 99, 102;
   --x: 61, 66, 66;
}
#side-bar .side-block div a img {
    filter: none;
    filter: brightness(0);
}
```

```
@media only screen and (min-width: 769px) {
#main-content {
    padding: 2rem 3rem;
    -webkit-box-shadow: none;
    -moz-box-shadow: none;
    box-shadow: none;
    border-left: none;
    border-right: none;
}
}
```

```
:root {
   --header-subtitle: "A Dream in Reality";
}
```

```
/*
   Лиминальная Тема
   [2020 Wikidot Тема]
   оригинальный код от Линча и Этоиле
   доработка и обновление от Айзека и МХ'а
*/

@import url("https://backrooms-wiki.wikidot.com/component:fantasque-sans-mono/code/1");
@import url("https://ru-backrooms-wiki.wdfiles.com/local--files/component%3Atheme/normalize-archived.css");
@import url("https://ru-backrooms-wiki.wdfiles.com/local--files/component%3Atheme/bhl-archived.css");
@import url("https://ru-backrooms-wiki.wdfiles.com/local--files/component%3Atheme/sidebar.css");
@import url("https://ru-backrooms-wiki.wdfiles.com/local--files/component%3Atheme/user-menu.css");
@import url("https://ru-backrooms-wiki.wdfiles.com/local--files/component%3Atheme/owindows.css");
@import url("https://ru-backrooms-wiki.wdfiles.com/local--files/component%3Atheme/forum.css");

:root {
   --theme-base: "black-highlighter";
   --theme-id: "liminal";
   --theme-name: "Liminal Theme";

   --logo-image: url("https://backrooms-wiki.wikidot.com/local--files/component:theme/logo.svg");
   --header-title: "Закулисье";
   --header-subtitle: "Вы бывали здесь раньше.";

   --body-font: Arial, sans-serif;
   --header-font: 'Fantasque Sans Mono', monospace;
   --title-font: 'Fantasque Sans Mono', monospace;
   --mono-font: 'Fantasque Sans Mono', monospace;

   --white-monochrome: 237, 233, 223;
   --pale-gray-monochrome: 255, 251, 240;
   --light-gray-monochrome: 160, 160, 160;
   --gray-monochrome: 72, 69, 60;
   --black-monochrome: 25, 20, 16;
   --bright-accent: 140, 136, 126;
   --medium-accent: 72, 69, 60;
   --dark-accent: 140, 136, 126;
   --pale-accent: 140, 136, 126;

   --swatch-topmenu-border-color: var(--medium-accent);

   --link-color: 230, 23, 68;
   --hover-link-color: 230, 23, 68;

   --background-gradient-distance: 0rem;

   --gradient-header: linear-gradient(to top,
      rgba(var(--medium-accent)) 0%,
      rgba(var(--medium-accent), 0.90) 100%
   );
   --diagonal-stripes: linear-gradient(transparent 0);

   --header-h2-font-size: calc(var(--base-font-size)*1.35);
   --header-height-on-desktop: 10rem;
   --header-height-on-mobile: 10rem;
   --sidebar-width-on-desktop: 20rem;
}

body#html-body{
   overflow-x: hidden;
}

div.wd-adunit{ display: none !important; }

#skrollr-body {
   background-image:
    radial-gradient(circle, rgb(var(--medium-accent)) 50%, transparent 0);
   background-repeat: repeat;
   background-size: 0.25em 0.25em;
   width: 100%;
   height: 10rem;
}

#header h1 a {
   line-height: 0.6;
}

#side-bar .side-block div a img { filter: none; }
#side-bar .heading p { font-family: var(--title-font); font-size: 1rem; text-shadow: none; }
@media only screen and (min-width: 769px) { #side-bar { padding-left: 0.75rem; top: 0; } }
@media only screen and (max-width: 769px) { #side-bar .img-links { padding: 10px 0; } }

#container {
   background-image: radial-gradient(circle, rgb(var(--medium-accent), 0.05) 50%, transparent 0);
   background-size: 0.25em 0.25em;
   background-repeat: repeat;
   background-attachment: fixed;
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
   background-image: none;
}

#header::before {
   content: "";
   position: absolute;
   height: 95%;
   width: 100%;
   left: 0;
   top: 0;
   background-image: var(--logo-image);
   background-size: auto 18rem;
   background-position: center;
   background-repeat: no-repeat;
   opacity: 0.5;
}

#header h1, #header h1 a {
   position: absolute;
   top: 1rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
   z-index: 0;
}

#header h2, #header h2 span, #header h2 span::before {
   position: absolute;
   top: 2rem;
   margin: 0;
   width: 100%;
   display: flex;
   justify-content: center;
}

#header h1 a::before, #header h2 span::before {
   text-shadow: .063rem 0.1rem 0.1rem #0c0c0c;
}

a.newpage {
   background: transparent;
   text-decoration: none
}

a.newpage {
    color: rgb(var(--newpage-color))
}

a {
    transition: 150ms cubic-bezier(0.4, 0, 0.2, 1);
    text-decoration: underline;
    text-decoration-color: transparent;
}

#page-title, .meta-title {
   border-color: rgb(var(--swatch-tertiary-color));
}

hr {
    border: none;
    background-color: rgb(var(--swatch-tertiary-color));
}

div.block-center {
   min-width: 30%
}

@media only screen and (max-width:768px) {
   div.block-center {
      min-width: 40%
   }
}

blockquote {
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.styled-quote {
   background-color:rgb(var(--pale-gray-monochrome));
   border-left: 0.5rem solid rgba(var(--gray-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.dark-styled-quote {
   background-color:rgb(var(--gray-monochrome));
   border-left: 0.5rem solid rgba(var(--pale-gray-monochrome));
   color:rgb(var(--white-monochrome));
   padding: 0.1rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   box-shadow: 0.05rem 0.1rem 0.3rem rgba(0,0,0,.25);
}

.dark-styled-quote a{
color: rgb(var(--swatch-menubg-medium-color));
}

.lightblock {
   background-color:rgb(var(--pale-gray-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.darkblock {
   background-color:rgb(var(--gray-monochrome));
   color:rgb(var(--white-monochrome));
   padding: 0.01rem 1rem;
   margin: 0.5rem 0 0.5rem 0;
   box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}

.darkblock a {
color: rgb(var(--swatch-menubg-medium-color));
}

.interwiki1_title {

    color: rgb(80,77,66);
    border-bottom: solid 1px rgb(80,77,66);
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
    color: rgb(80,77,66);
    position: relative;
    margin: 0 7px 0 5px;
    bottom: 3px;

}

.interwiki1_entry a, .interwiki1_entry a:visited {

    font-weight: bold;
    color: #b01;
    text-decoration: none;
    background: transparent;

}

.interwiki1_entry a:hover {

    background-color: transparent;
    text-decoration: underline;

}

div.scpnet-interwiki-wrapper {
    margin: 0;
    width: auto;
}
iframe.scpnet-interwiki-frame {
    border: inherit;
    width: 100%;
    height: 230px;
}
@media (min-width:768px) {
    div.scpnet-interwiki-wrapper,
    iframe.scpnet-interwiki-frame {
        width: 100%;
    }
}

#toc {
    background-color:rgb(var(--pale-gray-monochrome));
    border: none;
    border-left: 0.5rem solid rgba(var(--gray-monochrome));
    border-right: 0.5rem solid rgba(var(--gray-monochrome));
    margin: 0.5rem 0 0.5rem 0;
    padding: 0;
    box-shadow: 0 0.2rem 0.3rem rgba(0,0,0,.25);
}
#toc.floatright { margin: 0.5rem 0 0.5rem 0.5rem; }
#toc.floatleft { margin: 0.5rem 0.5rem 0.5rem 0; }
#toc #toc-action-bar { padding: 2px 2px 2px 0.5em; }
#toc .title { font-family: var(--mono-font); margin: 0; padding: 0.3em 2em; background-color: rgb(var(--gray-monochrome)); color: rgb(var(--white-monochrome)); }
#toc-list { margin: 0.5em 1em 0.5em 0; }
#toc-list a { transition:0.3s,text-decoration-color 0s; padding:0px 4px; }
#toc-list a:hover { background:rgb(var(--pale-accent));color:rgb(var(--pale-gray-monochrome));text-decoration:none; }

span.printuser a {
    transition:0.3s ease,text-decoration-color 0s;
}

span.printuser a:hover {
    text-decoration: none;
    color: rgb(var(--pale-gray-monochrome));
}

span.printuser img.small {
   transition: 0.5s;
}

span.printuser img.small:hover {
   transform: scale(4);
   transition-delay: 0.5s;
}

#avatar-hover-container {
   display: none;
}

#search-top-box-input {
    display: none;
}

#search-top-box-form input[type='submit'] {
    padding: 5px 10px;
    font-size: 100%;
    background-color: rgb(var(--medium-accent));
    border: 2.5px solid rgb(var(--pale-accent));
    border-radius: 11px 5px 5px 11px;
}

#search-top-box {
    right: -25px;
    top: 50px;
}

  #search-top-box-form input[type='submit']:hover, #search-top-box-form input[type='submit']:focus {
    text-decoration: none;
    text-shadow: none;
    background-color: rgb(var(--light-gray-monochrome));
    color: white;
    cursor: pointer;
    padding: 5px 10px;
    font-size: 100%;
    border: 2.5px solid rgb(var(--pale-accent));
    border-radius: 11px 5px 5px 11px;
}

@media only screen and (max-width: 768px) {
  #login-status {
    right: 6px;
    padding: 1px 8px;
    font-size:80%;
}
  #header::before {
    top: 11px;
}
  #header h1, #header h1 a {
    top: 17px;
    font-size: 150%;
}
  #header h2, #header h2 span, #header h2 span::before {
    top: 31px;
}
  #search-top-box-form input[type='submit'] {
    padding: 1px 8px;
    font-size: 80%;
}
  #search-top-box {
    right: 6px;
    top: 40px;
}
  #search-top-box-form input[type='submit']:hover, #search-top-box-form input[type='submit']:focus {
    padding: 1px 8px;
    font-size: 80%;
}
  #toc {
    display: contents;
}
  #toc #toc-action-bar {
    margin: 0.5rem 0 0 0;
    padding: 2px 0 2px 1em;
    background-color: rgb(var(--pale-gray-monochrome));
    border-left: 0.5rem solid rgba(var(--gray-monochrome));
    border-right: 0.5rem solid rgba(var(--gray-monochrome));
    box-shadow: 0 0.3rem 0.3rem rgb(0 0 0 / 25%);
}
  div#toc-action-bar a { padding: 0 4px; }
  #toc .title {
    margin: 0 0 0.5rem 0;
    padding: 0.5rem 2em 0.5rem 2em;
    background-color: rgb(var(--gray-monochrome));
    box-shadow: 0 0.3rem 0.3rem rgb(0 0 0 / 25%);
}
  #toc-list {
    margin: 0.5rem 0 0.5rem 0;
    padding: 0.5rem 1em 0.5rem 0;
    background-color: rgb(var(--pale-gray-monochrome));
    border-left: 0.5rem solid rgba(var(--gray-monochrome));
    border-right: 0.5rem solid rgba(var(--gray-monochrome));
    box-shadow: 0 0.3rem 0.3rem rgb(0 0 0 / 25%);
}
}

#footer {
    height: auto;
    color: rgba(var(--swatch-secondary-color), .7);
    font-size: 80%;
    margin: 0;
}

#license-area {
    --link-color: var(--swatch-primary-darkest);
    --visited-link-color: var(--swatch-primary-darkest);
    --hover-link-color: var(--swatch-primary-darkest);
    padding: 0.55em;
    margin: 0;
    width: auto;
    background-color: rgb(var(--swatch-menubg-medium-dark-color));
    color: rgb(var(--swatch-text-secondary-color));
    z-index: 11;
}

@media only screen and (max-width: 768px) {
@supports (display:grid) {
#footer {
    font-size: 10px;
}
#license-area {
    bottom: 0;
    margin: 0 auto;
    height: auto;
    font-size: .9em;
    line-height: 1;
    z-index: 2
}
}
}

#main-content .page-tags {
    border: 2.5px solid rgb(var(--pale-accent));
    border-radius: 11px 5px 5px 11px;
    padding: 5px;
    display: flex;
    align-items: stretch;
}

.page-tags::before {
    content: "Теги";
    font-size: 80%;
    font-weight: bold;
    background-color: rgb(var(--medium-accent));
    background-color: rgb(var(--medium-accent));
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 1px 6px;
    color:rgb(var(--white-monochrome));
    margin-right: 0.3em;
    border-radius: 9px 3px 3px 9px;
}

ul { padding-inline-start: 1rem; list-style: disc; }

#main-content .page-tags span { border-top: none; max-width: 100%; align-self: center; }
#main-content .page-tags span a { transition:0.3s,text-decoration-color 0s;padding:0px 4px; }
#main-content .page-tags span a:hover { background:rgb(var(--pale-accent));color:rgb(var(--pale-gray-monochrome));text-decoration:none; }
div.page-watch-options a { transition:0.3s,text-decoration-color 0s;padding:2px 2px; }
div.page-watch-options a:hover { background:rgb(var(--pale-accent));color:rgb(var(--pale-gray-monochrome));text-decoration:none; }
```

## The first day of Melody's first life. 01/01/2000

For as barren as the world she found herself in now was, it had at least rewarded her with some niceties. The process of learning she had to eat was painful. She knew the concept existed, although she didn't initially know it applied to her, and chewing every bite quickly turned tedious. One of the many crates in this infinite industrial backlot had brought her food. An entirely cooked meal, no less. Eating that was like having a sample of heaven dropped briefly in your lap.

The four cans of spam she'd found today were anything but that, though they'd have to do. The boxes varied their prizes, oftentimes giving her junk, but they were her main source of supplies. The world had generously gifted Melody with boots, baggy trousers, and a crumpled shirt. Hardly fashionable, Melody knew in the back of her mind, but it was good enough.

Turning a corner and into a hallway with some haste, having heard the animalistic screech of god knows what from the way she was planning to go, Melody pressed herself against the wall. Monsters weren't exactly aplenty here; the back of her mind flashed stray knowledge of such places that were, but the monsters that *did* reside here were not to be messed with.

Melody walked at a snail's pace forward, not wanting her loud boots to attract the attention of what was hungry behind her. She turned right at the hallway intersection, then left, then right again, and sat down when she believed herself to be safe. Having placed herself next to yet another crate, curiosity got the better of her, and she opened it up to investigate. Encased in a mix of bubble wrap and packaging peanuts was a squat cuboid of metal, a black circle in the top of one side, and a detachable square in one of the long sides.

Curiously, half-remembering how to operate such a device, she unfolded the detachable square and instinctively thumbed a switch. She watched the screen within the square, entranced by the shifting black border around the image within. Though choppy at worst and tolerable at best, it was *incredible*. Turning to look at the end of the device, she noticed it was in a state of liquidity. Strange, she thought, but these worlds—"scenes", the back of her head called them—were no strangers to strange things.

She pressed another button and began to record a small video to test it out, doing a slow pan of the hallway she was sat in. Curiously, she flipped the thing to face her again and rotated the square so she could see too. She'd seen herself before in the water, but never so crystal clear. She tapped her cheek, the squishy, warm thing that it was, and pulled her bottom eyelid down. She looked *so much* like the woman did. Where had she gone? The door had closed without her, and she'd waited there until hunger set in.

She ended her fun with the strange, new device; the enthusiasm to experiment sapped from her. Checking the video back, she noticed a sequence of numbers had been burnt into the footage at the bottom right in orange. 01/01/2000. She watched herself being surprised at herself and chose, ultimately, to delete what she made. The device she held onto.

## The last day of Melody's first life. 28/02/2003

*Snap.*

Melody waited for the lens of the camera to shift into a vertical aspect ratio before snapping the photograph of the teddy bear she'd got from a crate. She'd seen a bear from these boxes before—hell, she was sure she'd seen this exact make of bear some years prior, but that just made this moment better. The picture snapped, only marred by the date in the corner, and she smiled at the result.

After stuffing the camera into the water bottle holder of her backpack, she set off a second time.

She was starting to get used to this world, as much as it was a prison of her own making. Exits weren't exactly hard to come by, and whenever she found one, that familiar spot in her head burned with the knowledge of where they went. Scene-04.8 this, Scene-01.15 that, and it came to a point that Melody had *scene* them all before. She snickered at her own joke.

It was difficult to overstate the comfort that this eternal concrete world gave Melody. For as uninviting as it clearly tried to be, it brought a serenity and… simplicity to her. Whether she was in the areas with low ceilings, high ceilings, the areas unfinished, or the areas made of verdant plants (though she knew not to stay there for long), she felt comfortable. The rest of these realms were unpredictable, and it was a fool's errand to keep going within them. They, by nature, are infinite. One new level will always lead to another, and another, and another, and eventually one will just kill you.

Scene-01.3 could do that too. She knew that from all the times she'd nearly entered the perpetual darkness at the claw or maw of a creature, but the chances of death were predictable. She knew where they would come from, so she knew what to avoid. If there was anything unpredictable, she left it alone.

"Hey, don't touch that!" He said, pulling a teenage girl, around 14 perhaps, away from the corpse of a [[entity-8|man-like dog creature]].


*Unless it was one rogue element in particular.*


"Then why'd you bring me out here?! I-I just want to look at it, that's all! You don't let me DO anything!" The young girl complained, using all her strength to yank her freedom back from what seemed to be her father.


Melody watched them from behind a pillar, tilting her head curiously. She'd seen many little gatherings of other people; she distinctly remembered the men in tattered army uniforms she saw only two weeks after arriving here. They looked miserable, cooking god knows what over a fire. They kept checking some computer they had, a blue screen with a yellow logo in its centre, seemingly hoping. She never found out what for.

She wanted to approach, to speak, to interact, to *be a human*, but Melody never brought herself to do it. Not with them, nor with the people dressed in suits, or the women in medical gowns, or anyone between then and now.

"Hi, I'm, erm, Melody! I don't know where I came from, but my first memories are falling out of a pod and landing on my face!" Yeah, not happening. Melody didn't know much, but she knew her origins were not like most. She looked human, but she knew, deep down, she was no such thing. She knew all those middle-distance faces had childhoods, lives, memories, connections, things to relate to or hate each other for. Melody was… Melody.

As the father hauled the dead beast onto his shoulder and as the daughter continued to complain about not even being able to give her shot at carrying it, Melody took out her camera and snapped a photo of them as they walked away.

She looked at the picture, realised the liquid-like lens had made the photo horrifically vertical, and then deleted the voyeuristic snap.

*And then everything went a little wrong.*

Things went blurry. Shaky, weightless even. What felt, at first, like a pit in her stomach almost made Melody vomit. Her limbs felt like they were flailing, falling, like she was coming out of that pod anew, with a harness around her waist holding her back from the floor this time.

Then the harness snapped. The hug around her midriff was gone, and she fell onto…

*…onto…*

Melody opened her eyes and scrambled to be in any position other than on her stomach, the pose she was unceremoniously brought to life in. The squeak of linoleum hid her scared whimpers as she flailed onto her rear, but nothing hid the sound of her rapid panting.

*This is not Scene-01.3.*

"No!" She screamed, her vision getting misty from tears as she immediately embraced herself.

*Where's the magic door back??*

"No! No!" She repeated, not having words to convey her anguish any further.

She scrambled to her knees and slammed her palms against the tiles. Multiple times in multiple spots. The rhythm was carried on to the walls and, when she stood, the ceiling.

"There has to be a spot… Please!" She wailed, though there was no one to hear her.

When it was clear there was no fruit on this tree she was climbing, she curled up on the ground, hugging herself. She saw the camera in this new world, too, laying on its side not far from where she first landed.

The universe afforded her one kindness, at least. She just now wished she had kept more photos.

## The first day of Melody's second life. 06/09/2004

*Snap.*

The camera immediately fell to her hip once the photo was taken. Quick enough, she realised upon a glance through the viewfinder, that the image had become completely smudged from the downwards motion. Oh well. She didn't delete it.

Grunting with the effort, she pulled her backpack tighter on her shoulders and kept moving. Through one room, then to the next, a left, a left, a right, a straight on, avoid the down, and… repeat… repeat… repeat.

When hunger struck—purging the memories of those lovely, albeit rare, meals in Scene-01.3—she'd reach backwards, pull out the first can she could find, and either wrestle its tab with withered-thin fingers or behead the thing with the can opener. Either way, she was just doomed to eat more wet, slimy, cold, single-ingredient food.

This time it was peas. How…

She couldn't even feign an interest. Not even for a little joking remark in her mind.

---

"I…" She started, only to sigh and slump her shoulders, any energy she had sapped into the pit before her. The line of rooms she was following had ended… in a staircase down to the fifth floor of the complex. Her lips squeezed like she'd bitten into a lemon; oh, how she missed the taste of fruit, and she threw the empty can in her hand deep into the staircase. She watched it noisily clank against an ajar door just by the stairs.

"Uh—" she immediately uttered, seemingly having tossed her anger into the pit too and, with it, regained her senses. She immediately stumbled back from the opening and hid behind an upturned, slightly mouldy table. She only had to turn it a fraction to face the stairway, but if something heard her can and came up here, it's not like a table would protect her anyway.

Not for the first time, Melody completely froze.

Her breathing was slow and deep. Her hands went to clutch her boots to stop her feet from trembling. One hand immediately flew to her mouth when she heard something growl downstairs.

She shut her eyes. If she were going to die, she'd rather the darkness thereafter be something *she* chose. That, and the creatures down there, terrified her.

Something sniffed loudly, and with loud, aching joints, some part of its body tapped against the tin, making it roll away further. She could *feel* in her soul that the next loud snapping of joints was the thing looking up the stairwell, but as these creatures always did, they never came up.

The panic was for nothing. Deep down, she knew that. She let herself breathe.

It still took her a minute to poke her head back up above the table, the memories of the first time she went down one floor too many still replaying in her mind. She remembered how quiet it was at first, how rare monsters down there could be, but when her foot kicked a ceiling tile that had long dropped onto the floor…

*The snarling, the biting, the growling.*

*The fear of death still felt new. Even now, when it occurred so long ago.*

For not the first time since an encounter like this, Melody started to weep, using the table for support.

"Hello…?" A voice suddenly asked from the way she'd come. She immediately craned her head back, her vision blotted by her long hair covering her eyes, before it settled back down.

"Ohhh my god-" The man gasped, recoiling back as he saw Melody's face. She'd accidentally caught her reflection in the deactivated viewfinder screen before. She knew she wasn't pleasant to look at. Her bottom lip wobbled as she silently looked at the strange man before her, dressed in a leather coat and jeans.

*She stayed silent.*

"Do you need help?" he asked.

*She recoiled back. Her hands clenched the table tighter.*

"I-It's okay, I understand if you're scared… Everyone who's not one of us is at the start." He said, his expression becoming warmer. A smile. She'd not seen one in a long time, and one had not been directed at her in her entire life.

*She didn't react.*

"Maybe I should… start this over."

*He took a step forward. She remained still.*

"I'm part of a… I don't know what you'd call it. To me, they're just my family, but we help people like you! People who've accidentally entered our, uh, 'home', I guess you'd call it."

*He came to her side.*

"My name's Jacey. It's… nice to meet you."

*He smiled. She smiled.*

"We… can't get you out of here immediately… We sort of just delivered some people home an hour ago, but we can take you in and get you ready for when it's your turn. You'll be able to escape…"

*He offered his hand.*

*…*

*…*

*…*

*She took it.*

## The best day of Melody's second life. 12/05/2006

The bags were all ready, one each for the four of them. She noticed, too, that some things from the base had already been packed away. Ready for the move back up to the top floor, she supposed. They'd also have to deal with that newborn. She could hear it crying even now, the poor thing. Though she hoped it would be okay, her attention was fixed on the circle she and the others, not of the group, sat within.

"Where do you think we're going to end up?" Christopher asked, taking a small sip of lukewarm juice from his mug. Melody always found it fascinating how the old man was able to put anything in his mouth with such an impressive, snow-white beard in its way.

"No idea… I'm just hoping for somewhere safe." Hira replied with a chuckle, seemingly just as enamoured with Christopher's paradoxical beard as she was. Melody glanced over at Hira, meeting her eyes for a split second to see if they were on the same wavelength. *They were.*

"Maybe… the mall world. The, uh, [[level-122|neon one]], I mean. [[level-33|Not the decaying one]]," Tom added, shrugging nonchalantly.

"I-I-I think we could guess which one you meant… I like that scene." Melody said to Tom, nudging his shoulder gently. She was lying, of course. She'd never been to a 'neon mall world', though she did vaguely know it existed. Still, it would cheer Tom up and allow the group some needed banter.

"*Scene?* I have not heard that term in a hot minute, little lady…" Christopher chuckled, setting down his mug just by the right knee of his crossed legs. It was empty, so he *was* actually drinking from it. How did he ever manage that.

"Oh, well, it uh—" Melody stammered, her entire face quickly going four shades darker.

"Hah, it's okay! Keep that name alive, Mels… Lord knows the Backrooms is feeling the Leaders' absence." Christopher reassured, wiping his thin but well-aged face with a cloth.

*Leaders…*

The name stamped itself into that all-too-annoying part in the back of her mind. The bit that knew things, the nuisance that told her what to run from, the son of a bitch cancer that wouldn't *ever* give her answers.

"Melody…?" Hira asked, sharing the same worried look as the other three.

"What?" She asked, putting on a facsimile of a smile to her friends. It did little to quell them.

"Nothing," Hira replied, her smile about as authentic and genuine as Melody's own.

"Hey, how are we doing here?" A familiar voice cut in, making Melody's attempt at a smile turn instantly authentic.

"Jacey, hi!" She said, her voice raising an octave as her head swivelled to look at the tall, well-built man she'd come to know well.

*Those were weird thoughts.*

"Mel!" He said back with equal enthusiasm, slipping his hands into his pockets. His look became a little more forlorn, then. He glanced across everybody. "How ready do we feel? I, uh, won't be taking you myself. I'm not at that kind of rank yet, but it's… going to be a dangerous run. We can only guarantee so much."

"It's okay! I know the risks. But I am *desperate* to return home. My community needs me." Hira reassured; Christopher chuckled.

"I… don't have the highest of hopes for myself, but there's no point giving up!" Christopher said, chuckling in that very… Santa-like way he did. It felt a little more forced than usual, but she could understand why.

"No offence, but… anything's better than here. I miss [[level-11|the Capital]]." Tom meekly said, his look shy as he looked up at Jacey. It was a look that betrayed a thought not entirely unlike her towards Jacey.

*She was not going to get jealous of that. In a few hours, it wouldn't matter either way.*

*That realisation felt a little too brutal for her.*

"Uhm, Melody, how are you feeling about the trip down?" Jacey asked, his tone more nervous than with the previous three. His hands sank deeper into his pockets.

Melody stammered.

"Can I talk to you-?"

---

"You… you want to what?" Melody could see his thumbs fidgeting in the thick pockets of his leather coat. Despite how often he wore it, it smelled good. Better than her clothes. He must be hoarding some cologne.

"I-I know, it's an insane thing to drop now, but I've been thinking about it for a while! Honest!" Melody said, one more sentence away from a rather pitiful 'I'm sorry!' to him.

"No kidding, we've… planned rations around you, you know…" He looked away and back to the group. They were counting up the cans and putting them in backpacks. She also spied Anvil, who seemed to be hyping himself up in the corner, ready to take the other three away.

"It's just one more person. I'll loot my own food if need be." She said, almost going to try and take one of his hands, were they not both pocketed.

"You don't need to do that, I…" He said, trailing off yet again as he breathed in to regain composure. "You know what your staying means, right? You're no longer just someone looking to leave. You're one of us. That's what you become, there's no in-between."

"I know, I… You've all done a lot for me, and I can't just… leave after that! Where's the repayment? The thanks? Why can't the knowledge you've given me help someone else instead!" She said, practically pleading to Jacey.

He smiled at her, not for the first time.

"You are… too nice to other people. Even for our standards." Jacey chuckled.

The corners of Melody's lips tugged upwards towards her eyes, grinning broadly. She reached her hand into his pocket anyway, clasped it around his, and pulled it out. His hand was firm to the touch, definitely weathered by years of labour. She found herself quite enamoured by it. By the look on Jacey's face, so did he.

"We- uhm—" He stammered, looking down at their touching palms. They both blushed together. "When everything's said and done, wh-when we're all… back on the top floor, and we can afford to be loud, we like to have a little party. To celebrate getting more weary souls out of here. I'd be honoured for you to join us, if you're serious about this commitment." He looked down at his hand again at the utterance of the last word.

Melody looked down too.

"I am."

---

For how quiet and basic these people lived their lives, when Tom, Christopher, Hira, and Anvil were gone and they'd taken their supplies topside, she was surprised they were playing music. It wasn't anything *good*, just some generic-sounding beats from some little, crappy tablet of technology that sounded like it wanted to die. Curiously, unlike with tech of the last millennium, the tumourous part of her brain told her what it was. So, whatever this thing was, it was new. Past her knowledge. That was probably why Hira had it.

She was already missing them and was worried Anvil would have a hard time finding his way back. She didn't ask how he would, but she just assumed he had an intimate knowledge of the level or of where they set up shop. It *seemed* random to her, but then again, she wasn't a fully fledged member of this group. Not yet.

Though she could immediately tell parties were *not* her forte, the second the music, cheering, and lights were turned on, she could definitely appreciate the novelty of it. The event was a one-off done every few years, and Anvil was going to have *quite* the welcome when he came back.

"Mel!" someone called behind her. Though the signal from her brain travelled to her heel to turn, she was stopped in her tracks by a sudden embrace around her stomach. It made her freeze, much like a baby goat, she embarrassingly realised after the fact. It made her feel weightless, like she was being dragged somewhere against her will *again*. If the arms of the hug weren't from one specific person, she couldn't begin to fathom the memories the feeling would've spilt out.

"Jacey?! Hello!" She laughed, putting her hands gently onto his, rubbing them curiously. His front was pressed comfortably on her back. A good distance. It was still a warming sensation.

"Sorry, I didn't scare you, did I?" He asked, removing his arms slightly guiltily and skirting around her to stand in front of her. If he didn't misjudge the height of the nearby table, the motion to lean his elbow against it would've been rather smooth and suave.

"Only for a moment… Glad to see you're back. You didn't have to go out for me." She smiled, stifling a chuckle at his fumble.

"I just wanted to show good faith and thanks! I didn't mind scavenging on your behalf. Didn't even need to use a PC."

"Anything good?"

"*Nooope.* But that's not new."

Melody laughed at that, grinning and looking over him. She leant forward, quickly wrapping her arms around his and his back tightly, her palms lying flat on his shoulder blades. The side of her face lay on his chest. It was *really* firm. Melody felt herself shudder as his arms returned the favour.

"We're on hugging terms, are we? That's fast." Jacey commented. Melody could feel the vibrations of his voice in his chest, muffled only by her curly hair.

"*I like it. Do you?*" She asked, turning her head up to look his way. He looked down, and she felt her legs turn almost like jelly. He was basically holding her up.

"*I do.*" He grinned back, tilting his head and thinking back to a conversation just hours ago with her. Everyone was distracted, and she could see his mind working behind his eyes.

*Oh my god he's leaning down.*

*That dumb part of my brain could be really helpful right now and kick in!*

She went on her toes, helping close the gap as he leaned down. Her soft lips touched his, surprisingly, *also* soft lips. Her palms pressed tighter into his shoulder blades, seeking a closer and firmer connection. Her entire body jolted as the first kiss became a second. She had the horrible intrusive thought that everyone could be looking at them, but when they pulled back two extra kisses later, nobody was. Everyone was in their own world.

"I've not done that before," Melody said as she returned her heels to the linoleum. Her comment got a snickering rise out of Jacey.

"I haven't either," he replied. She could feel his racing heart behind that large chest of his. She supposed he could feel hers back.

Melody took a moment to look around the room. She spotted Anvil's girlfriend, who's daughter was currently in the care of the community's only elder a few rooms down. She seemed… upset. She at least had a drink to keep her company.

"Uhm— Y-You know, when Millin said she was pregnant, I kind of assumed it was like an… accident. I didn't think it would be possible to, erm, love in a place like this." Melody said sheepishly, her finger tracing lines on Jacey's back.

"You think we're the sort of people to… just be intimate on a whim? Our home doesn't have supplies that help *prevent* here."

"Ew, gross! I just… I don't know! It's shocking."

"I can see how it would be," Jacey said, matching her gaze over to the mother across the room. He must've seen her despondent gaze, but if he did, he was impassive. "This place is all I know. My parents found love here, as did their parents… I don't know how far back it goes, but you get my point."

"That's… really nice," Melody said, glancing over her shoulder to the door out.

"Plus, when someone's next in line to be the guide, it's seen as a good thing to… 'make another generation,' as it were." He chuckled, pulling her in just a fraction. An airy sound of shock escaped her lips as she rounded back on him.

"Hey, you're third in line to lead people out! Don't get any big ideas!" Melody laughed, her top teeth pressing into her bottom lip as she grinned a somewhat more sultry grin.

*Was she being flirty? Flaunty??*

"*Big* ideas, hm? That's flattering." His grin became cheeky and sleazy.

*God, this is fun!*

She made a mock sound of shock, separating only to playfully push his shoulder. She didn't put much force into the shove, but it's not like she could've moved him if she tried.

"We should *probably* keep this a little… friendly for all ages. I don't want Anvil to walk into anything weird when he gets back." She chuckled.

He didn't.

*Why is he looking at me like that?*

"Mels… Anvil's not coming back." He said, his otherwise matte eyes becoming textured with a thin veil of water. He reached and held one of her hands with both of his.

"Wh-What? Why?" she said, hoping a gulp would send her worries away.

"We… waited, remember? After you got that little snap of everybody and they left, we waited. When they didn't come back, we moved on. Anvil probably didn't survive."

"N…No! I thought we were just packing things up! We can't know that, can we?" Melody squirmed, momentarily trying to pull away from Jacey's hand before she realised it was the only thing grounding her.

"We have a very good idea."

"What if he uses a computer?!"

"That's never happened before. Believe me, we've waited many times."

"But his training!"

"It can only do so much!" He said, with a wavering present in his voice as a tear painted down his cheek and onto his shirt. "It's a sacrifice we *all* make one day, and personally, I wouldn't have it any other way. If we get people like *you* home, it's all worth it."

"But if he's not home, how do we know they…" Melody's jaw was wobbling. Through slightly blurred vision, she was yet again able to see Millim. Alone. Upset. She'd known the whole time.

"We just have to hope. We… pray to whatever gods put us here, to whatever gods *exist*, that they got safe passage. It's better than not trying at all." He slowly let go of her hand and took a step back, giving her time to mull it over.

"*Hira, I… Tom… Chris…*" She sniffled, looking back at the door. The room they'd chosen to party in was a dead-end one. The door in was the only one out.

To keep herself upright as the tears started to fall, she collapsed and clung to Jacey's body. He was right there to hold her back.

## The last day of Melody's second life. 03/04/2009

"Mels, y-you don't have to do all this…" Jacey murmured, his legs practically starting to calcify from how long he'd been standing still. To Jacey, it felt like it'd been hours. To Melody, it felt like it wasn't nearly long enough.

"Please just let me." She said, her voice still wavering and shaky, even now. She'd been crying ever since she woke up, and though the routine of the day had distracted her somewhat, the fact that she'd reached the end of the rope she'd been following had reopened all the wounds again.

"Melody, if this is the last—"

"It's not. Don't say that." She said sternly, her grip on the brim of his baseball hat rather firm as she tugged it down. Edging it to a perfection that did not exist.

"If it's the last time I see you, I-I don't want this to be my last memory of you. You won't want this to be your last memory of me, either." He reached to take her hand, his fingers forcing hers to interlock in a desperate plea to make her stop fiddling with his clothes.

"I can't… Please, pretend to be ill, eat something bad, throw up, just postpone it somehow! I-I don't care! I-I don't want to end up like—" Melody cut herself off. She didn't want to disrespect the dead. Millim had already endured enough suffering before it was her turn to be the guide.

"Then I'll have to do my best, won't I?" Jacey said, his breath shaky enough to rattle the floor.

"Your best would be better than mine…" She said, sucking on her lips as her eyebrows travelled south. Yet another scab was picked clean off.

"Hey… Don't think about that. We have to keep our spirits up!" Jacey said, forcing his tone to sound light and jovial, though Melody's scorn only worsened from the attempt.

"You might *die* today! How am I supposed to act positive about that!?"

"I… *Mels, please. Don't—*"

"I'm supposed to… what, just be happy with that? Knowing I haven't played *my* part?"

"Please—"

"You can stay longer! We don't know what the issue is, maybe we were trying at the wrong times of the month, or-or—"

"Not again… Not today. Please, Mels."

"Isn't it tradition to?" Melody's eyes were becoming large, needy orbs. On most days, such a face would've worked.

"It doesn't *matter*, Mels! I love you regardless! You haven't failed at a thing!"

"I have, though! I… I don't know what it is, I-I… we tried, didn't we?! We tried!" She shouted, causing everyone's heads to immediately turn her way. The only elder seemed the most sympathetic, and the group of outsiders she'd befriended looked petrified.

"Mel, I… We don't know if it was an issue with my body or yours! We'll never know, and that's okay! It's not a hard requirement, and I don't love you any less for what you weren't able to do!" They were both sobbing.

Melody shook her head but bit her tongue. She knew it was her fault. Of course, the only person ever to flop their ass out of some stupid fucking tube is the *only* one who can't carry children. I bet there's *no* correlation there. None! None at all! She didn't want kids anyway. They just cry, wake you up, shit everywhere, and…

God, she wanted one. She wanted *his.*

"*Please don't go…*" she croaked, wiping her eyes with her sleeve.

"I… won't go without getting a picture from your weird fucking camera." He said, trying to laugh. In a better situation, it may've been slightly amusing.

When the theatrics were over, decided by the others who were all ready to take supplies back topside, the expedition team of four (Angela, Gale, Dakota, John, and… Jacey) stood at the doorway, putting their best game faces on for the photograph Melody would take. Since Melody came, it had become a tradition to take one. She clicked the button, the flash blinded everybody, and then they were on their way.

She waited.

And waited.

And waited.

…

That night, as she watched other romances develop between those younger than herself, she sat alone at a table with a drink. She wasn't in the mood for a party.

She hated that Jacey was right. The only image of him she could pull was his face full of tears.

## The first day of Melody's third life. 14/07/2011

"You're hell-bent on taking that thing, are you?" Dotto chuckled, watching Melody thread a loop of rope around a specially drilled hole in the back of her camera.

"Sorry, I… It's sentimental to me. It's the only item I had that I liked coming in, and if this is the day I die, then…" She trailed off. What a horrid way to put it. The singular outsider she was helping turned her head and looked at her nervously. *Great. Well done.*

"Sorry, uh, I *am* ready. I guess I just expected more theatrics. I made quite the stir last time with… Never mind." She sighed, tying a knot in the rope and putting it around her neck. The camera was an awfully heavy pendant, but it at least gave her something to focus on.

"Are you okay?…" Una asked at her side, putting a hand on her back. The touch felt alien enough to her that her first instinct was to recoil. Una copied, flinching her hand back and making the contents of her rucksack jostle.

"I'm fine! I just had someone close to me do the exact same thing I'm doing right now. But it's what we *do* here. Even if I die, I'm going to make sure you reach safety. That's my promise." Melody reassured, putting her hand on Una's back to try to quell her. To copy Una's action. To show *she* was okay, too.

Dotto cleared his throat to get hers and Una's attention. They both looked over, gave the best look of confidence they could as he took a photo with the Polaroid they got last year, and placed the photo aside to develop once it flopped out the front.

"Good luck," was all he said before Melody and Una left.

---

/How far down have you gone before?" Una asked. She was following the right advice, keeping her voice at a quiet whisper. Whether it be Melody's acute learning or heightened fear of death, it still felt too loud.

"Floor ten, but shh..!" She said at a volume so low that only a monster could hear it. Let's hope, Melody thought, that they couldn't.

"I… okay. What one are we on now?" Una whispered, clearly struggling to see in the cone of Melody's flashlight. She did have awfully thick glasses, ones that had been cracked, apparently, for years before she even ended up in this place. At first, Melody felt pretty glad that this year had yielded only one person to save, but after learning just how much of a liability Una is, she was starting to realise the scales had evened themselves out.

Maybe there is a god after all. Maybe she'd kick its ass for what it took from her.

"Can you see okay?" Melody whispered to Una, stopping for a moment. She panicked, thinking she heard the telltale rolling, thudding, and slapping of the limb-beasts. But it was only an old air vent in the room next to them. The grate had dislodged, and the modicum of air being dribbled out was causing it to clatter. As long as it doesn't attract anything…

/Just about…" Una mumbled, using her sleeve to mop her glasses. The dust that hovered in the dull-tasting air was thick and grabby, clinging to whichever unlucky person was daring enough to enter these lower floors. As Melody had been well aware of during the last sleepless night, it was her turn.

"Good…" Melody trailed off, raising her flashlight to peer across the room ahead. Another dull, dead room. *Great.* She stepped forward, wincing as the rotting wood under her sole creaked like a spirit was being forced out of it. Down the next door… *yes.*

"We're on floor seven, by the way. To answer your question." Melody said, taking Una's arm as the pair crept ever-so-slowly across the current room and into the next.

The one with the stairwell.

"But soon to be on floor eight…" Melody said as they came to a stop. She flicked the torch upwards for Una to catch her grin in the darkness, but immediately after, her wrist swished back down to illuminate the next way down. She held back a weary groan, noticing that the long hallway in which the stairs descended was partially collapsed on its left side. Rotted beams and splinters of timber, mouldy pipes, dead electrical cables, and god knows what else blocked the entrances into all the rooms flanking it. Or, Melody realised more accurately, all those rooms had completely collapsed in on themselves.

*The way from here was about to get a lot more… linear.*

"Need help down the stairs again?" Melody asked Una, letting go of their arm to instead offer her hand. She could barely make out the features of her face, but her glasses raised a fraction as her cheeks curled into a faint smile, and she suddenly felt their palm on hers. Touch still felt alien, but she had someone depending on her. She squeezed Una's hand tightly, bringing her towards the staircase.

Melody could feel Una wince with her as the first step made a painfully loud, echoing groan under their feet, as did the next, and the next. Una's sight, Melody had come to learn, was about as strange and inconvenient as it could get. One lens needed prism to correct double-sightedness; she struggled to discern distance or, in fact, making sense of anything close to her face. She had a Goldilocks zone, her own little habitable ring in the solar system that was her eyesight, but where her foot met the stairs was far outside of that area.

Each step had to be gentle and slow. Each new creak threatened to alert an unseen creature. Each new step threatened a wobble and topple from Una.

"I-I bet you'll find it hilarious that I… wanted to be a pilot, once," Una said with a little snicker as she neared the bottom of the stairs. The situation the pair shared was absurd enough as it is, but Melody had to admit…

"Really?? No offence, but you in charge of a plane…" She trailed off, grinning just a little.

"No, I know, you're right. I gave it up pretty quick, I-I can't even see well enough for a driver's license. I think I just wanted to see the world," Una said. For as much as *she* was here to help *her*, Melody had to admit she was thankful there were no slip-ups on the way down.

She decided to keep Una's hand, purely to make sure she could follow down this even dingier, more dangerous floor. Especially more dangerous for Una, given all the new trip hazards. The floor was awash with debris.

"Careful of that bit of table on the floor there—" Melody cautioned, tilting her torch to look at a splintered table leg caught under a collapsed ceiling. When Una crossed it, Melody momentarily pointed the light upwards to the ceiling. She could make out the underside of the floor above, and it was practically undamaged. Strange.

"Um, did you care much for… exploring the world? Back before you ended up here?" Una asked. Almost tripping over a cable, Melody was thrown off by the question. She glanced over, and was thankful her unsure face was marred by the darkness.

"Ehh… Sure. So-so. My life was… busy. I didn't have time to think of much." She murmured, dismissing the question with a literal handwave that shook the light of the torch and made the way ahead blurry. Melody had made up so many excuses and lies to her friends over the years, she may as well catch a break at least once. She didn't feel like she'd get one after today.

"Oh. Then what *did* you do?" Una asked, though a gasp was forced out of her lips before Melody could even make up a reply. In the next moment, she was squeezing Melody's hand to keep upright as her feet knocked against something, kicking up a plume of dust at her ankle. Melody stopped in her tracks, her breathing slowing.

She listened.

She waited.

Nothing.

"Do you want to get your flashlight out of your backpack? You can watch where obstacles are at your feet." Melody said, tapping her hand rhythmically on her leg as she stopped and waited, letting go of their hand to do so.

"I should've done that a long while ago…" Una chuckled, laxing her shoulders so her bag straps slipped right off. She gripped the bag's handle to ease it onto the littered floor, carefully opened the zip, and pulled out a torch.

"Okay, now we can—" Melody felt her heart drop, and even though she was behind her and in total darkness, she *knew* Una's did too.

A snarl. An animalistic, growling howl emanated from down the corner. Bones and ligaments cracked as the creature moved. Did it hear them? Was it coming?

Melody did minute jerks of her wrist, knowing large motions would attract the ungodly animal down the hall. She was looking—begging—for another way that wasn't the way they were going. Where the beast surely was.

"In that gap. NOW." She hissed through her teeth, playing her flashlight to circle a crawlspace through debris into a partially collapsed room to their right.

"Really—?" Una squeaked in disbelief, zipping her bag back up.

"Do you want to live or not?" Melody asked firmly, jutting the torch towards the hole. At the very least, Una understood that.

She pushed her bag through first, making the pair of them wince as the objects within clattered against each other and some metal furnishing on the other side.

The cracking and breaking grew louder. Melody was sure she heard a loud, deep huff from the creature. Perhaps blowing off steam, ready to strike.

Melody kept the light on Una, not wishing to see the monstrosity that would remove her soul from her body if it chose to strike. She'd rather her last memory be the person she tried to save.

When Una just about wriggled through the hole and awkwardly flopped onto the other side, Melody was quick to dive in behind her. Thankfully skinnier than Una, Melody wriggled her way through and sat on the floor on the other side.

The monster was still moving. She could hear its creaking, weary body.

Then, just for a moment, she swore she heard two pairs of growls.

---

"Come ON!" Melody shouted, practically pulling Una across the ground. Had she not lost her backpack to the limbs in the vent some floors back, she would've been far too heavy to carry.

"I'm trying! Melody, I'm really trying!" Una wailed. She attempted to pick herself back up onto her feet, but something snagged her foot underneath the mulch of wood and rot under the floor. She collapsed onto her face. Glass shattered.

Melody froze, able only to turn her head over her shoulder. Creatures of nightmare were scuttling across every surface, making wails and sounds of *god* knows what, and they were coming. A tongue lashed out from some incomprehensible tangle of bones and hair, apparently something 'alive', and tried to pull her in.

"No!" Melody screamed, strode forward and collapsed her boot hard onto the tongue. The creature flinched, the pain on the monster's only flesh making its bones rattle, and it released her. Before another creature could drag Melody away to rip her apart into a puddle of viscera, she picked Una up and ran.

Left. *Wail.*

Right. *Screech.*

Forward. Across. Under. Left. Right. Left. Left. Down.

The creatures were starting to fight each other, each starving for human flesh as she descended the stairs. By her count, this was the final floor. They were so very *nearly* there.

She screamed as she skidded to a halt, probably having dropped Una in a different, less disciplined life. The room ahead of them was *filled* with beasts. Eyes and muscles unprotected by skin, rotted black teeth kept in the maw of a hunched-over beast, hands reaching out between every rotted wood panel on the wall, reaching for flesh to tear.

They *all* looked her way.

Melody turned back, making the split-second decision to dart through an intact metal door despite having no idea where it would lead. Had she hesitated to look right, the demons that were following her from the floor above would have torn her and Una into chunks of unrecognisable maroon.

She dropped Una to the floor and pressed the full might of her strength against the door, resisting the thumps and protests of the monsters trying to break their way in.

"*Mel?*" Una asked, getting onto her knees. Melody gasped, having assumed that the fall had knocked Una out cold. She had a few cuts underneath her eye, and the purple frame of her glasses was ruined on the left side where…

"I can't… Shit, the lens with the prism in it…" She whimpered, reaching two fingers to attempt to poke the lens, only for her fingers to tap through to her eyelid.

"Can you see?" Melody asked, grunting with the strength of holding the door back. A claw burst through, scratching her cheek and drawing blood.

"Not very well! Everything beyond… *that* is-is… double." She pointed to a rotting cardboard box some ways down the hallway they were in. It wasn't that far away at all.

Melody would've cried had her efforts not been focused on holding the monsters back. This was all a futile effort, she now realised. They had gotten *so* close, only to be killed here. She knew the second she let go of the door, it was all over for both of them. Had Jacey died like this, too? Had *everyone* died like this? Had she ever helped anybody? Was there even an exit on this floor?!

She began to hyperventilate; she didn't want to die down here anymore. She wanted to *help* people, not throw her life away for some dumb cause no one was even sure existed. She kicked her feet into the watery ground, trying to keep the door shut. She felt one of the hinges crack. Just a few more thumps and it would be all over.

"Mel?! Come on, we have to keep going, right?? We've got to keep trying!" Una begged, using the wall to get onto her feet. Her entire body was caked in aged, liquid rot.

"How?! This is it, we're screwed! We're…" Melody's voice wavered, unable to look Una, the person she'd condemned to death, in the eye. She blocked out their look of unwilling defeat, which quickly turned into hysterical wailing and sobbing, and looked ahead.

*Ahead…*

*Was that…?*

Her body moved without thinking. One stride forwards, her free arm grabbing Una's hand as the door exploded open behind them both. She was dragging Una, pulling her shakily onto her feet. She'd dropped her flashlight some ways back, but it didn't matter now. Melody felt the camera tied by the neck thud on her chest, momentarily blinding her with a sudden photo as she ran to the end of the hall. Before she even registered the existence of the glowing white hole in the floor, into which the mulch seemed to be eternally pouring, she tossed Una inside it.

It was either leave this world behind or leave life behind.

She felt the hot breath of unholy creatures on the back of her neck, but before anything could grab her, she was through the hole too.

---

The blinding white faded just in time for her to feel her face collide against concrete. Her body made a rather violent *splat* sound as it hit the cold floor, but all the forces she gained from falling were exerted elsewhere. She pushed against the floor, raising her upper half upright.

It had been a long time since she'd last seen this place, but she knew it well. Melody laughed like a crazed maniac. She was *home*. The concrete world had welcomed her back. If it had arms to give, she'd hug it.

She got to her feet and glanced around the lot, familiar only in architecture. Una was missing. Melody called out their name, but got no response. She'd made it through, right? She tossed her *into* the hole; she was sure of it. She couldn't have missed, that would be too stupid a mistake to make. Even if everything went so fast, there's no way…

"Una…?" she called out one final time, followed by a sigh and a shake of her head. She supposed that Una must've ended up on a different world. Maybe the exit takes you to the one you were kidnapped from or to a random world each time. It would explain why a billion monsters didn't follow through with her. If each hole *did* go to the same place, they wouldn't be able to process their victory before being torn to shreds. Though the creatures *did* stick to rules, they never went above the fifth floor, after all. Maybe they don't…

*Don't think about it. You did what you could. You did all you could to save the woman you were trained to protect. That's all that matters.*

She sighed. That nagging guilt clung.

"Hello…?"

Melody turned around in an instant. She thought the voice was Una, but only for a brief second. It'd come from a woman, but the accent was incredibly European. French, she believed.

"Hi…?" Melody replied, looking about the space awkwardly. This incredibly freckled woman had come from down a hallway just behind her, opposite where Melody was previously facing. She wore a dirtied blouse with an unzipped hoodie over it. For a world like this, her face was unexpectedly clean.

"Are you, erm, lost? You and your friend?" She asked, glancing over her shoulder before she walked closer to Melody. When she flinched, the woman paused only momentarily.

"Friend-?"

"You called out a name… Una, right?"

"I… That's nothing. She's not here." Melody disregarded her comment, looking away from the strange girl.

"If you've lost her, I… you really couldn't be in a better place. My name's Olivia. I, uh, come with me, and we can help you find her." She said, offering her hand.

"I… I…" Melody trailed off, her vision struggling to focus on their outstretched palm. Another group of people finding Melody on a whim, offering help. Could she do that again? She didn't realise it earlier, but she was now *free* of the last people she'd called home. To be dragged back into that same cycle…

"Olivia?" A man's voice called down the way the French-sounding woman had come. A man rounded the corner; he was attempting to grow a beard or goatee of some kind on a slightly nerdy, cute-enough face. "Oh, well! Hello, Miss?"

"Hi?" Melody said back. She watched as Olivia's face lit up as her hand went back to her side, turning to the new person.

"Justin, hey! Sorry, I heard this person calling out while I was counting supplies. I figured I'd help." She explained, rubbing her arm.

"Hah! Well, that's a good spirit… What's your name?" It took Melody a second to realise he was talking to her.

"Me? I'm… Melody. Parker." She said, looking between the two unsurely.

"Marvellous… like a, uh, song! Uhm, anyways." He clapped his hands together. "You've found us at a good time! Helping people is… *exactly* the kind of thing we want to be doing. If you're lost, the place we're working on is perfect for you!"

"Yeah, it is! You can come see it if you want? *You don't have to,*" Olivia added.

Melody looked across her face, then across his. She breathed in slowly, deeply. She looked at the camera around her neck and the soiled rags that were her clothes.

"What do you do? Just… help people?" Melody asked uncertainly, sinking her dirty hands into her crusty pockets.

"It's a little more… multi-faceted than that, but yes! Hah. We intend to expand far from this place, set up shop in more levels—"

"*Are we really calling them that?*" Olivia chimed in.

"Yes! Erm, we have a lot of people from all walks of life who are helping out with… various things. Er, technology, traps for the entities—"

"*I hate these names…*"

"—The point is it's good! I'm sure there'd be a place for you? We need all hands we can get barricading an area up to live in."

"I-I…" Melody trailed off, clenching her hands tight in her coat, gripping the seam of it tight.

She exhaled. She looked between the clean faces. She pondered.

…

"Okay. Bring me."

## The best day of Melody's third life. 30/03/2016

*Send.*

With a single click of her mouse, the page for PA19, now [[level-19|Level 19]], was made. She barely had to do work on the draft to finalise it, just a basic CTRL+F for "PA19" to replace all instances with "Level 19". A boring endeavour that should've been completed years ago. Bureaucracy really had a way of showing there was always a lower level of the barrel to scrape.

Sighing, she kicked her heels against the carpet and sent her chair rolling backwards into the mostly empty office, standing up once she was far enough away from the desk.

"You heading home early?" Derek Jett, one of Melody's workmates on [[level-4|Level 4]], asked, glancing over his monitor from the row behind hers. His glasses reflected the spreadsheet he was nitpicking over.

"Just a late lunch, Derek, that's all. I'll be back." Melody said, lying through her teeth. It was only when she walked out of the room and into the hallway that she realised it was a fib. Lying had become second-nature. She dug one hand into her clean hoodie pocket and felt her scalp with the other. This part of Base Omega always felt empty around now, when people were slaving away at documents within the large open spaces kitted with the best equipment the M.E.G. could find. The spaces between these rooms were empty.

Melody started to walk the halls between these workspaces. She passed a few spaces of those of a higher rank than her own. Asher's area, as weird as they'd been acting recently, the meeting room for the Overseers, Somalia's personal office suite…

"God…" Melody sighed, hanging her head. She stopped at a vending machine at a T-intersection. One way went to the hospitality area for any new arrivals; the other way went to the areas still being expanded into. The M.E.G. didn't use money—that was the ballpark of whatever antics were going on with the "B.N.T.G.", but these vending machines still used quarters. Once, that odd part of her brain burned with the recollection that she, maybe, once used different money. That area may well not exist anymore.

A can of Coke noisily cranked out of the vending machine internals and spat into the delivery bin. Cracking it open after reaching through the flap and grabbing it, she leaned against the wall.

She saw the fact she was even still allowed to *be* here was a miracle. Ignoring the fact she'd never told anybody anything about her past, the mistakes she'd made along the way… She assumed she'd be ousted by now. Justin must keep putting in good words for her.

She'd saved people, lots of people, but her mind always went back to the ones she couldn't. The ones who were murdered or changed because her lack of judgement. Her inability to do her job.

Jacob Gareths on Level 19.

Ailsa Davies and Reid Harris to the Veiled.

Maxwell Baldwin never had the chance to change his ways.

Diana Stewards may be alive, but she was doing god knows what with the B.N.T.G. She was part of a fracture in the group *she* was welcomed into. A fracture caused *by* her. If she hadn't gotten Arthur's sister murdered, maybe everything would've been okay.

How many more would die putting their lives in her care? How many more friends would she *lie* to, never telling them who she is, and how many of them would die before they ever got to know their friend? Would she ever tell anybody? Could she even word it? She lied to the man she wanted to be pregnant with once, so maybe she would never tell anybody at all.

She was sure she had an idea. She was sure her origins came from the Leaders. She still remembered the familial tinge in her mind when Christopher mentioned them all those years ago… He was probably dead by now, even if he escaped with Anvil and the others. At least they weren't in her care for her to fuck up. Una was probably dead, too. No one with her horrible eyesight could ever get far.

She downed her drink and crushed the can, tossing it at the bin opposite. It missed. She didn't pick it up.

Just as she was about to meander through the hospitality area, the part she knew would be empty, she heard some curious discussion going on down the other end. No one was supposed to be down *there*, either. Building work was halted until next Wednesday.

"*Oh, give over, David…*"A slightly posh voice chuckled a few rooms away.

"*What? You wanted to be alone, and we are alone! I cannot help comments.*" The other voice, noticeably Polish, replied.

"I know! We're just a little close *to* the areas people are in. I'd like to keep it PG." The posh voice replied with a little laugh. Curious, Melody tread towards the conversation, her travel masked by the carpets. Even while the repainting of the walls and replacement of the doors were going on in this Base Omega extension, the carpets were kept.

"*Ah, of course… Save the fun part of the day for when neither of us is working, right, Adam?*"

She followed left.

"*You. Are. Gross… Don't ever change.*"

She followed right.

"Ah… I would not intend on it."

…

"Oh, hello?" The Polish voice she now knew to be David said, glancing up from the stack of planks and rolled-up vinyl wood he and Adam were sitting on.

"Hi, uh, sorry," Melody started.

"See? I told you! Far too close!" Adam said, looking up to Melody with a flash of embarrassment in his eyes.

"I-It's okay! I'm not here to rat you out or… anything. I'm not supposed to be out here either," Melody said. She smiled for a moment in the doorway, but when the endorphins even slightly tickled her brain, she took a step back. Not again.

"Are you not? Then why be here at all? Waiting for somebody yourself?" David asked playfully, not acquainted enough to realise what scar on Melody's heart had just been tugged at.

"No, no, definitely not… I'm not a, uh, dating person… shall we say. I can tell you two are, and I don't want to get in the way of anything." She apologised, rubbing the back of her neck.

"Oh, no no! No apologising needed… Is work a tiny bit boring for you, hm? Melody, right? Your name and face show up on a lot of work."

"Oh— you *are* Melody! Wow… Yeah, your name shows up a lot for level explorations," Adam added.

"It doesn't much these days. I stick to a lot of internal things…" She said, kicking at the carpet.

"Still, you do a lot of commendable work," Adam said, glancing at his boyfriend and contemplating. David shared his gaze, shrugged, and reclined back further. "Listen, we're here because office work is *boring*, and this is the closest we can get to escaping it without leaving our post and being reprimanded. I won't pretend to know your shift schedule, but if you'd *like*… you can hang out with us for a little while."

"You are just going to casually offer a third into our lovely little thing we have going on?" David joked, immediately being elbowed in the stomach.

"*Ignore* him. He's crass like that. I'm not interested in women." Adam apologised.

Though Melody snickered, she kicked her feet against the soft floor again. It was *almost* a step forward, but the rest of her body lacked the commitment.

"I… I don't know. Derek will probably notice that I'll be gone too long…" Melody mumbled. He wouldn't. She knew that. He'd be too busy making love to his spreadsheets to notice if Level 4 collapsed around him, let alone her absence. She just couldn't do this again. Not another Jacey, or Una, or Ailsa. Melody was… Melody. She'd have to be content with that eventually.

"Oh, he will not notice… That man is too busy making love to his spreadsheets to notice anything going on. Things could EXPLODE behind him, and he would not care!" David cackled, gesturing wildly with his hands to *really* emphasise his point.

Yet again, Melody laughed. Adam did too.

"Don't pressure her! If she doesn't want to chill, she doesn't have to. If you're worried about having your ear pulled, don't worry… We can always chat some other time?" Adam suggested, putting his arm around his boyfriend to try and quell some of his energy.

Melody smiled.

Melody stepped forward.

---

"*You* coined Level 106, hm? I had a nightmare about that place once, you know!"



"You really don't have to make things about *you*, David…"



"But it is true! It was scary!"



"Imagine how she felt! She *lived* there!"



"Guys, it's okay! There are… parts of my life there I don't want to talk about, but other parts I can?"

---

"So—wait. It's actually Da*w*id…?"



"That's another person confused…"



"You can't blame me! Why not just call yourself Dawid? It's a unique name?"



"It is… How it is said in Poland, but the name *is* David. It is just, ah… a regional variant. Like red and grey squirrels."

---

"My way of speaking is not an act! It is just how I learnt English! I did it without that… [[object-25|silly lip balm]], I learnt it on Earth!"



"It's not me you have to convince, David!"



"It sounds like it's gonna be hard to convince me, though…? What, we have to get you high?"



"Yeah, then he brings out *all* the contractions and colloquialisms… if it wasn't for his beautiful accent, you'd think he was native to America."



"*There are more English-speaking countries than your home one, Adam… and I cannot help how language works! I speak good when normal and speak… different when enjoying myself.*"



"*Ew.*"



"Not like that!"

---

"That'd explain why I've not seen you two much around here…"



"That and we blend in."



"I do not! I am magnificent."



"*Right, right… course, David. Yes, you are.*"



"*Tsh.* I've not gone to the city level yet myself. I kinda want to wait until Base… whatever it's called is finished being built. But I mean, if you two have a room there already, I could stop by?"



"You should! I know we've *all* been to outdoor levels, but I can't overstate just how much… How much *better* they are for your mind. The sky's always blue, the vistas are always beautiful, and the rivers are surprisingly clean to swim in."

---

"Oh fuck me, look at the time."



"Oh shit! You should've got back *ages* ago, huh, Mels?"



"Don't tease me! I bet Derek's gonna kick my ass… Oh fuck, oh shit…"



"He won't! I bet that he'll be there *right now*, slaving away at his sheets. I'll bet you a can of [[object-1|Almond Water]].



"Oh yeah? And how would we give one to each other?"



"Simple. Meet me and David at Base, uh, whatever we call it in [[level-11|Level 11]]. We'll be milling around."



"Hm…"

….

"You're on."

## The last day of Melody's third life. 01/11/2024

"Hey, look at me. Can you see me? How many fingers am I holding up?"


"Uhm… Four."


"You're not cut, are you? Where were you? What happened?"


"I don't know."


"You… don't seem to be concussed. That's good. Where are the others? Do you know?"


"I… Already told all of you. I don't know."


"Just tell me what you can, okay? It doesn't have to be much."


"Can't you just leave me alone??"


"Please, this situation is… it's urgent. We all assumed, knew, even, that where you all went was safe! You're not going to be dragged through the dirt for going somewhere you shouldn't have. You had *no* way of knowing. Just tell us *anything*."


"It… I don't know, okay! My friends just started to vanish! A-a-and die! Is that what you wanted to hear?! It was just a… blink and you'll miss it body stealer—that's IT! Now GO AWAY!"


"I… we're sorry."

---

Melody wasn't sure how long she'd been sitting; all she knew is she looked ridiculous in these [[pa98|Halloween clothes]]. A bog-standard, generic witch. What a pitiful, stupid, generic outfit. She supposed it at least matched the pitiful, stupid, generic woman it was attached to.

She hugged the space blanket tightly around herself, both to keep warm and to hide the embarrassment. There was a large sticker over the M.E.G. logo on the blanket's exterior, replaced haphazardly with an "M.E.O.D." one. She hung her head.

The bureaucrats and newspeople were all gone. She was finally where she wanted to be. She was somewhere she loathed, somewhere she existed only between the monotonous days of her many, many lives.

She was alone.

She wasn't part of the expedition into PA98, but she damn well authorised those journeys into yet unknown corners of Level 4. It was *her* idea. This was *all* her idea. Adam and David wanted to put on a nice Halloween party to lighten up her spirits. After the *last* catastrophe she caused.

Now they were dead. Digesting in pieces within the bowels of a monster that didn't even know their names.

Just like Jacey once was.

Normalcy had been snatched from her again.

She never told Adam Porter or David Ghettson her past or how she struggled with who she was. She was just… Melody to them. Good old, reliable Melody. The girl you call to hang out with, to borrow something from, to do an errand for, or to have do an errand for you. That was her, alright! Why be *anything* more when you know you're barely what you pretend to be?

They died ignorant, like all her friends before. They were just two more friends in a long line who never even knew her.

The activity in Base Omega's halls was starting to die down. The working day was beginning, and everyone in this new group had computers to be in front of. They all passed right by Melody, not even giving her a second thought. When they were all in their rooms, she was right back where she wanted to be.

"Hello."

Melody's eyes widened. This woman's single, basic utterance had taken the breath right out of her lungs. She looked up. She jumped back. She pressed her back against the sofa she was on.

"*Y-You…*"

An aged woman stood opposite Melody. She had similar olive skin, similar curly (albeit greying) hair, similar (yet sagging) cheekbones, and a similar stature. She wore a tattered coat branded only by a patch on its right breast pocket. The original colours were diagonal streaks of grey and maroon. They'd been recoloured yellow and blue.

"I know… I um… thought I would be better at this," the old woman said.

She had *some* nerve.

"Why not be *earlier* at this? Why not… Years ago!" Melody shouted, stumbling to her feet and throwing the blanket to the ground. To hell with the embarrassment underneath.

"Melody?" She said, staggering back and holding her hands forth defensively.

"No! Don't… 'Melody' me! You… you LEFT me! You made me and… tossed me away in the same fucking moment! Do you have ANY idea how much I struggled?!" She shouted, taking thumping strides towards her facsimile, making them walk backwards each time. Though the distance was still slowly being closed.

"I-I-I can imagine, really I can! I've read all about how you've—" Melody wasn't going to let her have *anything.*

"Oh, really? Yeah? You've read about me. Well done! You didn't actually *help* me, though, did you?! Fair enough, when I was on 106, I don't even know how I got there, but after?! Why not come to me after Ailsa and everyone were murdered! What about the fucking Veiled war and the rest of the [Crimson Forest](https://backrooms-wiki.wikidot.com/crimson-forest), after Gaius, the Maidens, Level 13.1! Why *now*?!" She spat, being close enough for the globules to splatter against her lookalike's chin. They really *were* similar. She sometimes thought that was something her brain made up.

"Melody!" The old woman wavered.

"ANSWER ME!"

"Because I-I-I couldn't! Really, I couldn't! I wanted to—you're like my daughter!" She trembled, panting and pressing her back against the wall. Monster or not, backing an old woman into a corner like this wasn't exactly becoming of her. She stepped back.

"You… waited. I have *nothing* left now. My friends in 106 are dead. My first friends in the M.E.G. are dead. My… The people who were meant to be my friends going into the M.E.O.D.?! They're dead! Are you just here to mock me?" Melody sniffled. She didn't mean to show weakness, even to someone as harmless and… maternal-looking as her duplicate.

"I… know." She said, closing her eyes and taking an extended moment to think. When her mind was made, she put strain on her back to pick up Melody's blanket, gave it to her, and sat.

"I'm not sitting with you," Melody said indignantly, though she did clutch the blanket under her neck.

"Please?" she said, noticeably with a wheeze.

…

---

"We were… always worried about our technology going into the wrong hands. Ever since we made *you*, we knew this wasn't technology to wave around," the woman Melody now knew to *also* be named Melody said.

"1976… I'm… that old?" Melody asked. The woman chuckled in a way identical to how Melody did.

"I looked just like you once! We ditched the whole program early on because it… wasn't a good idea that wholly worked, and we wanted to focus on other ideas. Ideas the technology actually lent itself to."

Melody tilted her head down, her gaze landing on her hips and stomach. *The idea didn't wholly work.*

"Then why did you keep me?" Melody looked at her own hands. Palms, then backs. They looked… faker now.

"Because you were basically my daughter. I was never fully involved in the project. I only got one clone commissioned. When the others were destroyed, I… the idea of you dying kept me up at night. I moved you to our secret control scene." The older Melody said, looking as though she were reminiscing on better times. Melody supposed that those times probably were.

"But you didn't awaken me until…"

"Until the very last day that I could, yes…" She fiddled with a silver band around her finger. One of the few pieces of jewellery she wore. "I didn't want the other six to know that I was keeping you. We were already dealing with *so much*. Keeping our identities a secret and hiding all kinds of projects from the public was hard. I wouldn't have dreamed of adding pressure to my friends."

"But they died never knowing."

"That… they did. [[level-22|Emstable]] killed everyone they could, far more than I think I'll ever comprehend… I don't know why they took me as a prisoner instead of… killing me. I *wanted* them to kill me."

"Don't say that," Melody butted in. *Why did she butt in?*

"It's true! Things had been over for *years.* We were all dead men walking since the destruction of Oh-Nine-Nine." She shuddered, wiping her eye with her sleeve. Melody copied. "But they took me as a prisoner instead. I was a… a showpiece for their people, I suppose. 'Look, we beat the Leaders! We have their last remaining figurehead as a trophy!'"

"I… I guess that explains why you weren't around to help me during the stuff with the Veiled." Melody exhaled.

"I spent a long time picking my way out of Level 22's rubble, Mels… And after that, I needed time to myself. It was 16 years ago by then, b-but… It was the first time I ever got to reflect on everything that happened." The older Melody was starting to cry.

"Melody…?" Melody asked worryingly.

"We… fought for so long. So many people died. Not just soldiers… a lot of innocent people were murdered. On *their* side, too. We weren't good people either. And look at the Backrooms now… It was all for *nothing*. No one needed to die, no one needed to fight—everything's going on as if nothing happened. We've been forgotten. My life's work was… for nothing."

Melody watched the tears drip down her creator's face, sometimes getting snagged in the wrinkles before continuing on their descent to her lap. All of the older Melody's life had seemed pointless. Everything came back to where it started. Isolation. She'd changed nothing.

She understood that feeling intimately.

"I… try to make amends now, at least. I like trying to help people who are lost. I'm [[the-travellers|not the only person who does it]], but… At least I know I'm doing something. Even if on my own."

Melody looked down at herself, along the stripey right arm that was her witch outfit, and threaded it around her… mother's back. She watched her flinch from the alien touch, recognising and relating to the instinct.

"I… I'm sorry for creating you. It wasn't my right." Her mother choked, swallowing a modicum of guilt noisily.

"It's… okay. You saved a life, that's worth something, right?" Realisation hit her mother's face. Melody couldn't be happier.

"*God, you sound so much like me…*" Melody's mother laughed, wiping her eyes again and sniffling into her sleeve. *Gross.* Melody knew she did the same all the time.

"Well, there's only one side of the family I could be getting my genes from." Melody chuckled, the sensation awkward but genuine.

Her mother shook her head, playfully ashamed at the attempted levity. With a groan characteristic of the elderly, she got onto her feet.

"You have a life to carve out, but I'm glad I… I'm glad I came. Groups like these aren't for me anymore, so… I'm glad we could meet."

"You're… going?" Melody felt her heart break. "You can't leave me alone a second time?"

"You've grown! You don't need me… I certainly don't deserve you, that's for sure." She turned to start walking.

"No!" Melody protested, getting up onto her feet. "I… I don't have anything here either! I don't have *anything* more to give groups!"

Her mother turned to look at her. She couldn't read her face.

"I… Melody, dear…" She closed her eyes, rubbing her temples. "Do you really have nothing?"

"Not after yesterday… Maybe we could help people… together? You do it on your own, why can't we both do it?? I spent two decades wanting you in my life. I… still want that!"

She didn't reply.

"I… don't want to be stuck in these same walls forever. Not when I've got no one to live for."

"Melody, this… Are you sure? Are you *sure* you want to come with me?"

Melody stopped herself.

For once in her life, she had a decision that was wholly her own.

She didn't get to choose to be made, to be taken to Level 106, to watch her friends die thrice over, or to watch the organisation that *welcomed* her be turned on its head more times than she could count.

For once, the branching pathways of her life were entirely her own to decide.

She just had to be sure the choice she picked was the one she wanted to follow.

## The first day of Melody's new life. 01/11/2024

## *. . .*

"Yes, I do."

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/fragment:level-106-2)
