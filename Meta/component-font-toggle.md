---
title: "Font Toggle"
slug: "component:font-toggle"
source_url: "https://backrooms-wiki.wikidot.com/component:font-toggle"
type: "Meta"
wiki_tags: ["common-component", "component"]
rating: 6
word_count: 349
aliases: ["Font Toggle", "component:font-toggle"]
---

# Font Toggle

> [!abstract] Font Toggle
> **Type:** Meta · **Rating:** +6
> 2 min read
> **Tags:** `common-component` · `component`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/component:font-toggle)

W A R N I N G
**PLEASE DO NOT TOUCH THIS PAGE WITHOUT STAFF PERMISSION.**

**This is a template page used internally by the Backrooms Wiki.**

---

Toggle FontToggle Font



Hello! so you want to make a font toggle, huh? kinda like that one on the top right of the page? I gotchu!

This component is developed by [Abdallah Amr](http://www.wikidot.com/user:info/abdallah-amr), but is heavily based on an older version made by [CutTheBirch](http://www.wikidot.com/user:info/cutthebirch), and is inspired by another more developed version by [JamiMyst](http://www.wikidot.com/user:info/jamimyst), I just modified some stuff to make it more customizable.

just throw this in your page, sort your variables, and it's gonna do the rest for ya!

[[include :backrooms-wiki:component:font-toggle
|font-import=FontImportFromGoogleFontsHere
|font-family=FontNameHere
|font-size=FontSizeMultiplier (optional)
|off-by-default=a (optional)
]]



What? I didn't say what each variable does? Yeah fair point, here, have a table with each one or whatever idk

| Parameter | Optional | Description |
| --- | --- | --- |
| font-import |  | This is the @import font clause to import the font you want to use. You can generate this for sites like Google Fonts. |
| font-family |  | This is the name of the font family itself, you should find this in the same place you got the font @import clause from. |
| font-size | ✓ | This number represents a multiplicative factor of how big the font will be rendered. You can use decimal numbers. |
| off-by-default | ✓ | Set this to "a" to switch the toggle to be off by default. |

now any div (or span if you wanna be fancy) with the class toggle-font will be affected! you make one of those like this:

[[div class="toggle-font"]]
Put your contents that will switch font here
[[/div]]



the following is an example code you'd use in a Blanche page:

[[include :backrooms-wiki:component:font-toggle
|font-import=@import url('https://fonts.googleapis.com/css2?family=Italianno&display=swap');
|font-family=Italianno
|font-size=2
]]



oh also here're all the CSS color variables if you want to mess with those for some reason, the names should be self-explanatory:

```
[[module css]]
a.font-toggle {
  --font-toggle-background-color: var(--light-gray-monochrome);
  --font-toggle-border-color: var(--black-monochrome);
  --font-toggle-text-color: var(--white-monochrome);
  --font-toggle-hover-background-color: var(--gray-monochrome);
  --font-toggle-hover-border-color: var(--light-gray-monochrome);
  --font-toggle-hover-text-color: var(--white-monochrome);
}
[[/module]]
```



Have fun!

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/component:font-toggle)
