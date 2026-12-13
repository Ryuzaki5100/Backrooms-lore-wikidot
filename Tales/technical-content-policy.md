---
title: "Technical Content Policy"
slug: "technical-content-policy"
source_url: "https://backrooms-wiki.wikidot.com/technical-content-policy"
type: "Tales"
wiki_tags: ["_licensebox", "guide"]
revision: 11
updated: "23 Sep 2026 15:58"
word_count: 3724
aliases: ["Technical Content Policy", "technical-content-policy"]
---

# Technical Content Policy

> [!abstract] Technical Content Policy
> **Type:** Tale
> Updated 23 Sep 2026 · rev 11 · 17 min read
> **Tags:** `guide`
> **Source:** [wikidot](https://backrooms-wiki.wikidot.com/technical-content-policy)

The following policy describes the rules regarding the technical aspects of our site, The Backrooms Wikidot. It includes guides, requirements, and prohibitions that you are expected to follow whenever you publish an article, whether technical or not, on the site. If your content is not compliant with the policy, and we modify it, we will notify you via Wikidot PM. (You may only revert such edits if you wish to fix the errors a different way — NOT to revert to and leave an erroneous version up on the site.)

If you have further questions, please take them up with [[meet-the-staff|staff]] or raise your questions in the discussion section!

This policy was based on [the same policy](https://scp-wiki.wikdot.com/technical-content-policy) on the SCP Wiki, licensed under CC-BY-SA-3.0. It was originally adapted by [scutoid studios](https://www.wikidot.com/user:info/scutoid-studios) and later amended by the wiki's Technical Team.

<details>
<summary>1: File Hosting</summary>

All page content (themes, components, images, HTML, attached files, and text) must be hosted on The Backrooms Wiki. Content cannot be crosslinked from other Wikidot sites, even the [official sandbox site](http://backrooms-sandbox-2.wikidot.com), as staff must be able to manage all content of the page. The only exception is for using a Cross-Site [[Include]] for components from the [Wikidot Snippets repository](http://snippets.wikidot.com); however, a user may request to port a component to The Backrooms Wiki, which would go through the normal Techlight process.

All files should have a file extension appropriate to their file type: a PNG image file, for example should be called "level-achromatopsia.png", not "level-achromatopsia".

Files larger than 4 MB may not be uploaded without staff approval. Generally, files should be less than 2 MB in size.

Images are subject to specific restrictions:

- Images should be below 1 MiB in file size and should not have dimensions significantly larger than their appearance on screen.
  - Note that the default width for the standard image-block component is 300 px, so, for instance, an image with a width of 1200 px would be too large. Larger images may be uploaded, provided the reduced-size file is the one actually displayed.

- Images should be compressed into a lossy format, like WebP (.webp) or JPEG (.jpeg/.jpg).

- Staff and users are permitted to shrink images that are too large as described above using the [[component-image-resize-widget|Image Resize Widget]].

- Images on Art Pages or large video files on any page may be hosted on one of the allowed external sites, provided the site is in control of the author. This is the list of permitted sites: **GitHub**.
  - The staff team is open to including new hosting sites as long as they are permanent[^1], available worldwide[^2], licensable[^3], and manageable[^4]. If you know of a site that meets these criteria, feel free to suggest it.

- Note that, for both art pages and regular pages, **hosting files via Discord is not allowed.** Such links will expire with time and become broken.

*Due to a bug, uploaded SVGs may not be correctly recognized by Wikidot. See [here](https://scp-wiki.wikidot.com/forum/t-13344795/uploading-svgs#post-4655686) for more information.*

Font hotlinking (from sites like [Bunny Fonts](https://fonts.bunny.net)) is permitted if in compliance with the [CSS Policy](https://backrooms-wiki.wikidot.com/css-policy)!

</details>
<details>
<summary>2: ListPages and Offsets</summary>

If an offset-based article requires the creation of child pages, those pages must be created in the fragment: category, and they must be named according to its parent page and index. If the parent page is renamed, the fragment pages must be as well.

For instance, if a user posts a page my-story, then each of the offsets could be named fragment:my-story-0, fragment:my-story-1, etc.

All fragment pages must be listed in the page source, for instance:

```
[[div class="remove-others"]]

[[module css]]
.rater .page-rate-widget-box { /* removes gap */
   margin: 0;
}

@keyframes badrate { /* bar flashes red when in deletion threshold */
  from {box-shadow: 10px 10px 0px 200px rgba(255,0,0,0.8) inset;}
  to {box-shadow: 10px 10px 0px 200px rgba(255,0,0,0) inset;}
}
[[/module]]

[[div class="rater" style="display: inline-flex; flex-direction: column;"]]
[[module rate]]
[[module ListPages limit="1" pagetype="*" range="." category="*"]]
[[div style="height: 0.1rem; background-color: rgb(var(--gray-monochrome)); background-image: linear-gradient(to right, rgb(var(--bright-accent)), rgb(var(--bright-accent)) [[#expr 100*(%%rating%%+((%%rating_votes%%-%%rating%%)/2))/%%rating_votes%%]]%, rgb(var(--gray-monochrome)) 0); [[#ifexpr %%rating%% <= -1 | animation: badrate 2s infinite; ]] "]]
[[/div]]
[[/module]]
[[/div]]

[[/div]]
[[/div]]

[[module css]]
.module-rate {
   margin-bottom: 0.5em;
   text-align: right;
}
[[/module]]

[[iftags +component]]
[[=]]
+ This is required to use on ALL pages.
[[/=]]

+ How to Use:

> @@[[include :backrooms-wiki:component:rate]]@@

You can also use
> [[include :backrooms-wiki:component:rate align=left/center]]
To change the component's alignment.
[[/iftags]]
[!-- --]

[!--
Fragment pages:
https://backrooms-wiki.wikidot.com/fragment:my-story-0
https://backrooms-wiki.wikidot.com/fragment:my-story-1
https://backrooms-wiki.wikidot.com/fragment:my-story-2
--]

[[module ListPages category="fragment" parent="." order="created_at" limit="1" offset="@URL|0"]]
%%content%%
[[/module]]
```

(Pages with more than 10 offsets may choose to list only the number of the starting fragment, 0 or 1, and the number up to which the fragments extend.)

Fragment pages must be parented to their host page, regardless of whether parent pages are used as a selector for the ListPages module.

The usage of redirect modules on fragment pages is forbidden.

If a page's tags on an offset-based article would present a significant spoiler for the reader, then, as a special exception pursuant to Tech approval, tags may be hidden on the first offset only by use of the [[component-hide-tags|Hide Tags component]].

</details>
<details>
<summary>3: Link Shorteners</summary>

The use of link shorteners is strictly prohibited on The Backrooms Wiki. Since the character limit allowed on a wiki page provides ample space to avoid any concerns, it was decided that they are unnecessary. Furthermore, as they disguise links and make the destination unclear to the user, they pose a mild security concern. QR codes are likewise not freely permitted. Their use for ARG-style (Alternate Reality Game) pages or other legitimate purposes may be approved by the technical team after evaluating each case individually and ensuring that they are not being used with malicious intent.

</details>
<details>
<summary>4: ListUsers and Username Mentions</summary>

The ListUsers module allows authors to call upon the username of a reader, and insert that username into an article. However, it also limits content to only be accessible to users who both have an account and are logged into it, meaning that users who are not logged in or do not have an account cannot read parts of the article.

To prevent this, whenever this functionality is to be used, it must be done through the [[component-listusers-1|ListUsers]] component, rather than the base Wikidot functionality. This component allows for alternative content to be displayed to a logged-out user, and should be used to present an equivalent version of the gated content that does not reference username.

</details>
<details>
<summary>5: Parenting</summary>

*Wikidot permits pages to be assigned a single [parent](https://www.wikidot.com/doc:site-structure#toc6), which appears at the top of the page with navigation links called "breadcrumbs". These are used to show that articles are related to a particular article.*

Supplement pages, like interview logs, should be parented to the main article that they relate to. 'More by' pages must be parented to their creator's author page, if they have one.

Due to Wikidot limitations, if an author wishes to parent their page to multiple articles, they should use the following code, rather than the standard parenting feature:

```
[[div class="pseudocrumbs"]]
[[[parent-page-url1|Title of First Parent Page]]] » Title of Child Page
[[[parent-page-url2|Title of Second Parent Page]]] » Title of Child Page
[[/div]]
```

Authors may assign the parent of their page as they wish, provided it does not interfere with the technical implementation of other pages that they do not have authorization to edit.

Site staff are authorized to assign page parents to improve site navigation and accessibility.

</details>
<details>
<summary>6: HTML and Javascript</summary>

Keep your use and number of [[html]] and [[iframe]]s to a minimum! Always try to recreate any interactive or dynamic functionality with pure CSS before considering using an html module and javascript code.

Javascript that is malicious, not compliant with the site license or cannot be justified to the Tech Team must be removed. Use of malicious scripting or exploitative page elements may result in disciplinary action.

Any HTML or javascript in a page may not take actions outside of the page itself (e.g. sending unsolicited emails or accepting payment), transmit information about the reader with or without reader consent, or perform an irreversible action. Cookies and local storage are permitted if they are strictly necessary for the proper behavior of the page.

Page content may not automatically open links that the user has not clicked on. Using CSS to create the illusion of a pop-up within a page is completely acceptable.

Minified HTML, CSS, or Javascript may be used, but the un-minified full source must be disclosed and publicly available. Like all other content, they must be available under the site's license (CC-BY-SA 3.0), though it may be dual-licensed with another free/open source license.

</details>
<details>
<summary>7: Hard-coded Themes/Components</summary>

All hard-coded themes/components should receive at least 1 tech critique from a Techlighter or a Techlighter Trainee. If a hard-coded theme/component is already used in a page, it needs to go through a full Techlight process before any other page can use it.

A hardcoded component is defined as a potentially reusable visual or page structure feature with a specific styling or behavior defined directly on the page via a css module or an html/iframe block. This includes CSS, JavaScript, or HTML that significantly alters the appearance or functionality of a page.

</details>
<details>
<summary>8: ThemePreviewer Module</summary>

The [ThemePreviewer Module](http://www.wikidot.com/doc-modules:themepreviewer-module) lets you remove the [[component-theme|Site Theme]] so that you can add other theming on top of it. Due to security concerns, users are **not** allowed to use this module on their pages on their own. To achieve the functionality usually desired by the use of this component, use:

- [[component-bhl-revert|bhl-revert]] to revert the theme to the base Black Highlighter theme.
- [[component-css-revert|css-revert]] to remove the site theme completely.
- [[component-show-sidebar|show-sidebar]] to remove the hover functionality on the sidebar.
- [[component-toggle-sidebar|toggle-sidebar]] to make the sidebar revealed by clicking a button.

If you have applied [[component-bhl-revert|bhl-revert]], and want to have a toggled sidebar, use [[component-toggle-sidebar-base|toggle-sidebar-base]].

</details>
<details>
<summary>9: Unmodifiable Page Contents</summary>

These page components must always remain usable. You may not hide them as part of a format screw page.

The color and appearance of these components may be modified if in compliance with the [CSS Policy](https://backrooms-wiki.wikidot.com/css-policy).

- User module / login status
- Search functionality
- Page tags
- Article metadata (for instance, the [[attribution-metadata|Attribution Metadata]])
- Rating module
- Translation module
- Side bar
- Top bar
- Wikiwalk navigation footer
- Adult splash page (if relevant)
- [[component-preview|Page Preview component]]
- [[component-license-box|License box component]]
- Page information and buttons (e.g. edit, rate, history, etc.)
- Wikidot advertisements (violation of the Terms of Service)
- Wikidot footer
- Wikidot license information
- Licensebox

</details>
<details>
<summary>10: 'More by' components</summary>

*Authors are permitted to create a page for listing other works by them, which they may use on their articles as a way of directing readers to more of their work and/or providing recommended reading.*

'More by' pages must exist within the more-by: category. The page's UNIX name (i.e. the part of the URL that is preceded by the category) must be identical to the creator's username as it appears in the URL of their Wikidot user info page. For example, a user named John Backrooms would have the UNIX name be john-backrooms

If the author changes their username, they must update the URL of their 'more by' page, if they have one, and they must also update all pages that use it to point to the new page location.

</details>
<details>
<summary>11: URLs</summary>

New pages must be created following the wiki's naming conventions:

- Levels, entities, objects, and phenomena must be named according to the following system: CATEGORY-NUMBER-DECIMAL. For example, the url level-1-5 is used for Level 1.5.
- For tales, POIs, groups, canons, series, and unnumbered levels/entities, the recommended URL is the one created according to Wikidot's automatic name-url encoding system, truncated after the first four words (or earlier if the title is shorter). Authors may choose a different URL if they believe it better suits their article as long as it reasonably represents the title.
- Alternative pages may be named using the format authorname-pagename or canon-pagename. For example "praetor3005-level-0" or "desolation-level-0". If it's the second time you're posting one with the same URL, simply add a "2" after it (and so on). As for the name of the page in itself, it must be different than its inspiration page (for example "Floor 0" or "The Yellow Halls" instead of "Level 0 - "Threshold"" for a standalone, or "Desolation Level 1 - "Concrete Lots"" for a desolation canon page).

New pages must be created in the appropriate category:

- Components and templates must be in the component: category.
- Themes must be in the theme: category.
- Fragment pages must be in the fragment: category.
  - A "fragment" is any page that is created for a single, specific regular page for the presentation of its content, and are not intended to be viewed directly.
  - Fragment pages are not subject to their own voting rating, but the voting rating of the page they are meant to be included within.
- 'More by' pages must be in the more-by: category.
- Art pages must be in the art: category.
- Archived pages must be in the archived: category.
- Trimmed pages must be in the trimmed: category.

All other pages must be in the main category (a.k.a. "_default:"). Use of other categories requires Tech Team approval on a case-by-case basis.

*This means that your page URL may not contain colons (:), as the text before the colon will be interpreted by Wikidot as a non-default category.*

</details>
<details>
<summary>12: Format Requirements</summary>

All articles published on the site must comply with the [Final Format Check](https://backrooms-oversight.wikidot.com/final-page-format-check/).

</details>
<details>
<summary>13: Redirects</summary>

*Wikidot provides the [Redirect module](https://www.wikidot.com/doc-modules:redirect-module), which, when added to a page, causes any browsers visiting it to instead load the destination page. This can be disabled by appending /noredirect/true to the page's URL.*

Users are never permitted to add a redirect to an article that is not theirs. Additionally, staff approval is needed to use redirects. All pages containing redirects must bear the redirect tag.

Redirects may not point to pages off of the main wiki, including sandboxes or other Wikidot sites. Fragment pages may not contain redirects.

</details>
<details>
<summary>14: Page Titles</summary>

All pages must have a title: it may not be blank. This is because ListPages selectors and forum pages have rendering issues if the title field is empty. A page's title may be hidden with CSS to create the appearance of not having a title.

Users can make the displayed title of their page different from the system page using the following code:

```
[[module CSS]]
#page-title {
    display: none;
}
[[/module]]

[[div class="meta-title"]]
New Title Here
[[/div]]
```

</details>
<details>
<summary>15: Level/Object/Phenomenon/Entity (LOPE) Titles</summary>

Not to be confused with **Page Titles**, Level/Object/Entity/Phenomenon (aka LOPE) titles are the text that follows its associated link on their respective hub pages with the following format:

[[[Level/Object/Phenomenon/Entity XXX]]] - "Title of Level/Object/Phenomenon/Entity"

The link part ([[[Level/Object/Phenomenon/Entity XXX]]]) represents the Page Title of the article; which should not be used to substitute the metadata title (Title of Level/Object/Phenomenon/Entity). The visual display of the link (as it appears in the list, not its URL) may be altered under special circumstances, such as when Groups of Interest use alternative naming conventions (like "Asset" and "Liability" by the B.N.T.G.).

To ensure technical and parsing compatibility, there are limitations to ensure standardization and avoid issues with site technical policy.

Titles must be *primarily composed of plain text*, and are reasonably accessible to screen readers. For example, "zalgo text", misusing mathematical characters as alternate "fonts", and use of the Private Use Area (PUA) would be prohibited, as well as excessive usage of emoji. However, this does not preclude the use of non-Latin characters when appropriate.

- Example of appropriate usage of non-Basic Latin and Latin-1 Supplement Unicode characters: Entity XX - "血の涙" ("Tears of Blood")
- Example of inappropriate usage: Entity XXX - "𝐃𝐄𝐀𝐃 𝐁𝐎𝐃𝐘" (Mathematical Bold Capital letters used for stylistic purposes rather than mathematical notation.)

Limited formatting for accurate representation of text may be permitted with Technical Team approval. For instance, use of superscript or subscript for strictly technical information (e.g. "H2O" or "21024 bytes"), or use of the "ruby text" CSS class for CJK-compatible text displays. Use of these features for "stylistic" reasons is not permitted.

---

In addition:

- Use of CSS modules and/or external stylesheets to supplement titles are prohibited.
- Use of inline formatting are restricted to the following:
  - **bold** (**bold**)
  - *italic* (//italic//)
  - underline (__underline__)
  - strikethrough (--strikethrough--)
  - teletype ({{teletype}})
  - Escaping with @@
  - color (##blue|color##)
    - Use of color syntax to render text invisible, obscure or otherwise difficult to read is prohibited.
  - [[span]] with inline CSS (no class). Only the following properties are allowed:
    - All font properties
    - All background properties (excluding use of external or encoded images)
    - padding properties
    - All border properties
    - color
    - All text-decoration properties, text-shadow, letter-spacing, word-spacing
    - box-shadow

The Tech Team reserves the right to edit titles and alter formatting if deemed too disruptive or deleterious to accessibility and legibility. Determination of violation is subject to Technical Team's discretion.

</details>
<details>
<summary>16: Preview Content Policy</summary>

The [[component-preview|Preview component]] can be added to the top of the page to expose a hidden but query-able blurb for an article. This may be any text which accurately or usefully describes an article at a glance or in summary. However, there are limitations to ensure standardization and avoid issues with site technical policy.

Blurbs must be primarily composed of plain text, as defined in the **LOPE Titles** section.

- Syntax blocks (e.g. [[div]]), custom CSS (inline or through modules), and use of components are prohibited.
- Use of inline formatting are restricted to the following:
  - **bold** (**bold**)
  - *italic* (//italic//)
  - underline (__underline__)
  - strikethrough (--strikethrough--)
  - teletype ({{teletype}})
  - Escaping with @@
  - Inline center text (= at the start of a new line.)
- Use of the component is limited to pages in the default category.
- Blurbs must be at least one sentence or equivalent in length.
- Blurbs should describe, summarize, or provide a hook for the article they reference. Off-topic or inappropriate blurbs may be subject to edits at the discretion of the Curation Team.
- Blurbs should not be disruptive, such as containing excessively many paragraphs. This is determined at staff discretion.
- Blurbs may contain links when appropriate, e.g. to a series it's a part of, or to a sequel/prequel article.

The Tech Team reserves the right to edit blurbs as necessary if deemed too disruptive or deleterious to accessibility and legibility. Determination of violation is subject to Technical Team's discretion.

</details>
<details>
<summary>17: Renaming and Moving</summary>

The following section refers to the Wikidot function called "Renaming", which allows users to change the url of a page they have posted. This is also sometimes colloquially known as "moving".

**Be careful with renaming, as it can leave extant links elsewhere on the internet voided when a page moves. In many instances, these links cannot be edited or are not under the control of the original author, and those links will now either link to a nonexistent page or an entirely different one. This is simply a warning to be careful about renaming, not a prohibition against it entirely.**

Deleting pages is technically considered renaming due to circumstances in the Wikidot backend. This is considered an auxiliary usage and is not covered in this policy.

Renaming Pages:

Users are allowed to request renaming pages under their control from staff. They may request to put the article in any valid slot they choose. The renaming process itself is done by staff, and users are not permitted to use the renaming function themselves.

Co-Authored Pages:

In the case of a co-authored page, you must consult with your coauthor(s) to make sure they are also willing to rename a page. If you have full control over the article due to your coauthor's absence, you can proceed as normal. If half or more of the coauthors are not willing to rename, you can not rename the article.

</details>
<details>
<summary>18: Deletion</summary>

CSS themes and components are treated like normal pages in that other users are not permitted to make major changes to your work. Small mistakes are considered equivalent to spelling and grammar errors and may be corrected by any well-meaning user.

CSS themes and components operate under a slightly different deletion policy. They are eligible for *archiving* once they fall under the deletion range (which is 0 or fewer rate points for themes), at which point it will no longer be permitted for use on future pages (articles that included the theme prior to its archiving may continue to use it). If, at any time, an archived theme is no longer included on any page of the wiki (either because the pages that used it were themselves deleted or because the authors removed it), it will be deleted from the site.

A user may contact a member of the technical team directly to request permission to refactor a published theme that does not comply with the site's technical, visual, or accessibility standards. Approval of such a request is entirely at the discretion of the staff.

</details>
<details>
<summary>19: Functionality</summary>

If your theme/component doesn't function in the major browsers (Chromium, Firefox, Safari, mobile) in a way that completely breaks navigation, function, or accessibility, it needs to be **removed** (or at bare minimum, removed from include blocks) from the site, then fixed, in that order. Our first priority is compatibility, function, and accessibility.

</details>

<details>
<summary>‡ Licensing / Citation</summary>

Cite this page as:

> "[[technical-content-policy|Technical Content Policy]]" by Backrooms Wiki Staff, from the [Backrooms Wiki](http://backrooms-wiki.wikidot.com/). Source: [[technical-content-policy|https://backrooms-wiki.wikidot.com/technical-content-policy]]. Licensed under [CC BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- - _

  + Embed citation as HTML- Embed citation as HTML

  "<a href="https://backrooms-wiki.wikidot.com/technical-content-policy">Technical Content Policy</a>" by Backrooms Wiki Staff, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/technical-content-policy">https://backrooms-wiki.wikidot.com/technical-content-policy</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>.

---

For more information about on-wiki content, visit the [[licensing-master-list|Licensing Master List]].

</details>

### Footnotes

[^1]: 1 . Only websites that do not delete media files or inactive accounts after any period of time are permitted.
[^2]: 2 . The site must be freely accessible worldwide. Sites like Imgur, which is banned in the UK, would not be acceptable.
[^3]: 3 . The site must not impose licenses that are incompatible with those of our wiki on files uploaded to its platform.
[^4]: 4 . The site should allow you to access your file whenever you want and, if necessary, delete or rename it.

<details>
<summary>Source & license</summary>

‡ Licensing / Citation ‡ Hide Licensing / Citation Cite this page as: " Technical Content Policy " by Backrooms Wiki Staff, from the Backrooms Wiki . Source: https://backrooms-wiki.wikidot.com/technical-content-policy . Licensed under CC BY-SA-3.0 . _ + Embed citation as HTML - Embed citation as HTML "<a href="https://backrooms-wiki.wikidot.com/technical-content-policy">Technical Content Policy</a>" by Backrooms Wiki Staff, from the <a href="http://backrooms-wiki.wikidot.com/">Backrooms Wiki</a>. Source: <a href="https://backrooms-wiki.wikidot.com/technical-content-policy">https://backrooms-wiki.wikidot.com/technical-content-policy</a>. Licensed under <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA-3.0</a>. For more information about on-wiki content, visit the Licensing Master List .

</details>

---
[View this page on the Backrooms Wiki](https://backrooms-wiki.wikidot.com/technical-content-policy)
