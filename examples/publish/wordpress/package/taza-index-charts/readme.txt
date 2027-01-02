=== Taza Index Charts ===
Contributors: tazaae
Tags: charts, dubai, housing, rent, research
Requires at least: 6.5
Tested up to: 7.2
Requires PHP: 7.4
Stable tag: 1.0.1
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html

Explain one of five Dubai housing and living cost indices in a post. Optionally show a monthly chart with a visible source note.

== Description ==

Add a Shortcode block to an article and select a series. The default block is a local explanation with no links and no external requests. Optional charts use the latest graphic at the time the browser loads it. The chart can change after publication. Use a dated local copy for stories that must retain the original numbers.

= Series =

* pressure (default) compares rent growth for renewals and new leases.
* affordability relates one-bedroom rents to a reference income.
* costs describes a model consumer basket including rent.
* supply explains the limits of registered project completion data.
* yield explains which costs are deducted in the city rental yield model.

= Examples =

Local explanation only

`[taza_index series="costs"]`

Image without an added credit line when you attribute the graphic elsewhere

`[taza_index series="yield" mode="image"]`

Image with plain text attribution

`[taza_index series="supply" mode="image" credit="text"]`

Framed chart with linked attribution

`[taza_index series="affordability" mode="frame" credit="link"]`

= Attribution and licences =

The default mode is summary. The default credit is none. Charts require site permission. The optional credit is independent of the chart. Omit it if you provide attribution elsewhere. Choose text for plain source addresses or link for clickable links to the exact study, the licence and the source notice. A frame also contains the provider's own links. To avoid links in the chart caption, use image and text. Invalid choices produce no output. Feeds omit images and frames but retain the chosen caption and credit.

Plugin code is GPLv2 or later. No third-party datasets or charts are bundled. The original Taza graphics use CC BY 4.0. Keep the source and licence with any reused graphic, indicate changes and review the per-study data notice before reusing underlying data. A clickable backlink is optional.

= External services =

With site permission enabled and mode image or frame, a visitor's browser can request the selected chart from https://taza.ae/research/desk/ under the corresponding study path. Images load chart.png. Frames load embed.html and may load its associated graphic. This displays the latest available chart. The service and its delivery network receive the visitor's IP address, request time and headers, potentially including existing cookies subject to browser settings. The embed asks browsers to omit the referring page URL. A frame is sandboxed without script permission. Following a source link visits the linked site.

The plugin adds no analytics, cookies, scripts or server-side data calls. It stores one per-site permission. The administrator's setting is not a visitor consent mechanism. Review applicable privacy requirements before enabling remote media and use summary wherever visitor consent is required and unavailable. Clear page caches after changing the setting.

* [Service terms](https://taza.ae/terms/#research-feeds)
* [Privacy policy](https://taza.ae/privacy/)
* [Chart licence](https://creativecommons.org/licenses/by/4.0/)

== Installation ==

1. Upload the ZIP using Plugins > Add New Plugin > Upload Plugin, then activate it.
2. Add a Shortcode block containing `[taza_index]` and preview it.
3. To use hosted media, review Settings > Taza Index Charts and enable external charts. Copy one of the examples from that page.
4. Check the published post on a phone and in a private browser window.

== Frequently Asked Questions ==

= Why is there a caption without a chart? =

Check site permission and mode. The summary mode never loads media. A browser, page security policy or cache can also affect remote media. If the host is blocked, the explanatory text remains in the article.

= What happens when I remove the plugin? =

Replace shortcodes in posts before deactivation to avoid showing raw shortcode text. Deleting the plugin removes its setting on the current site. Clear cached pages.

== Changelog ==

= 1.0.1 =

* Allow charts without an added source note when publishers provide attribution elsewhere.

= 1.0.0 =

* Five series, local captions, optional media and source notes.
