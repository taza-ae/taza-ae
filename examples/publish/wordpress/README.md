# Taza Index Charts for WordPress

Help readers interpret a Dubai housing or cost-of-living chart without leaving an article. Choose a local explanation, an image, or a hosted chart with its own source notes. No API key, runtime package, visitor tracking script, or post editor extension.

[Browse the five studies](https://taza.ae/research/press/sources/#indices) · [Preview the charts outside WordPress](https://taza.ae/research/press/sources/index-embeds.html) · [Source and privacy notes](package/taza-index-charts/readme.txt)

## [Try a temporary WordPress site](https://playground.wordpress.net/?blueprint-url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaza-ae%2Ftaza-ae%2Fmain%2Fexamples%2Fpublish%2Fwordpress%2Fblueprint.json)

This demo opens WordPress Playground in your browser. It installs the [published plugin archive](https://raw.githubusercontent.com/taza-ae/taza-ae/80ca7bedada75b47d4b6f1d8e307ed1733c1448c/examples/publish/downloads/taza-index-charts.zip) in a fresh, disposable site and creates one example page. You will see five local summaries and source links. The sample page explains how to enable hosted charts. The demo does not sign in to or change your own site. [Inspect the demo setup](blueprint.json).

## Publish a chart

**Upgrading to 1.0.1?** If external charts are already enabled, existing image or frame shortcodes without a credit can now load remote media. Review those posts before upgrading. Choose `mode="summary"` to keep a caption local.

1. Download [taza-index-charts.zip](https://raw.githubusercontent.com/taza-ae/taza-ae/main/examples/publish/downloads/taza-index-charts.zip). Use Plugins → Add New Plugin → Upload Plugin. Activate it. Avoid the automatically generated GitHub source archive.
2. Add a **Shortcode** block. Paste one line below. By default, only a self-contained explanation appears.
3. To display hosted graphics, review **Settings → Taza Index Charts**, enable external media and decide where to show the source. Check the published page on mobile and desktop.
4. To stop loading media, disable the setting and clear any page caches. Replace remaining shortcodes before removing the plugin.

| Editorial use | Shortcode |
| --- | --- |
| Compare changes in rents without loading a chart | `[taza_index series="pressure"]` |
| Explain how a rent budget is modelled | `[taza_index series="affordability" mode="image" credit="text"]` |
| Put a cost basket alongside a story | `[taza_index series="costs" mode="image" credit="link"]` |
| Explain why project completion differs from handover | `[taza_index series="supply" mode="frame" credit="link"]` |
| Explain which costs the yield estimate excludes | `[taza_index series="yield" mode="summary" credit="link"]` |

All five series support the same modes and credit choices. Unknown values for these three options return no output. Arbitrary URLs and HTML are ignored. If the shortcode name is already in use, this plugin leaves the existing shortcode in place.

**Choose a format for your story.** A hosted graphic can change as the series is revised. Check the period shown in each study, which can vary by series. Use a dated copy and a source note for an article tied to a historical number. Remote images suit narrow columns. Frames reserve 760 pixels and may scroll. If media are blocked, the article still contains the explanation and selected credit.

## Privacy and links

* Defaults are `series="pressure" mode="summary" credit="none"`. The plugin loads no media and adds no links by default. No scheduled jobs or outbound WordPress HTTP requests. One site option stores the administrator’s choice.
* The administrator must enable external charts. Editors choose `mode="image"` or `mode="frame"`. Since 1.0.1, leaving out the credit attribute does not suppress the graphic. If your article already credits the chart elsewhere, `[taza_index series="yield" mode="image"]` shows the image without an additional credit. Feeds omit media and retain the chosen caption.
* Text prints plain source addresses. Link inserts the study, chart licence and underlying data notice as visible anchors. The framed document has its own links. Use image plus text for plain attribution with no generated anchors.
* Opening a post with remote media may share the visitor's IP, time, headers and existing cookies with Taza and its delivery network under the browser's cookie rules. Media use no-referrer. Frames have no script permission. A frame may load its own chart image. The plugin has no visitor consent banner. Use local summaries where consent is required and unavailable. [Privacy policy](https://taza.ae/privacy/) · [Service terms](https://taza.ae/terms/#research-feeds)
* For sites with a restrictive content security policy, ask the site administrator whether https://taza.ae is permitted for images or frames as applicable. The plugin makes no changes to site security policies.

## Compatibility and licences

Requires WordPress 6.5+ and PHP 7.4+. Use maintained versions for production. Tested as a single-site installation. Network-wide cleanup on Multisite is outside this release. Direct ZIP upgrades are manual.

Plugin code and tests are [GPL-2.0-or-later](LICENSE). Hosted original Taza charts are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Preserve attribution, source, licence and any modification notes when copying a chart. Underlying data retain their separate notices. No charts or datasets are bundled.

## Build and test

Run from the source root. Builds need Python 3.9+. The optional integration suite uses Node, npm, curl and WordPress Playground. Its first run downloads test dependencies. The plugin itself has no runtime dependencies outside WordPress.

```sh
python3 qa/package.py
cd qa/runtime
npm ci --ignore-scripts --no-audit --no-fund
curl -fsSL https://downloads.wordpress.org/plugin/plugin-check.2.2.0.zip -o mount/plugin-check.zip
sh run.sh
cd ../..
python3 qa/verify.py
```

The direct build includes an Update URI to avoid conflicting updates from unrelated plugins. The separate WordPress.org candidate omits that header. Only the direct ZIP belongs in a downloadable release. WordPress.org listing requires a separate submission and review.

Tests use the WordPress plugin installer filesystem routines, activation, shortcodes, permissions, privacy defaults, settings, feed rendering, uninstallation and anonymous front-end rendering. The checker runs local static checks on the directory candidate. The verifier compares 180 outputs across the two distributions and two WordPress/PHP combinations, then makes live GET requests to the 23 public URLs. These checks do not certify compatibility with every editor, theme, cache or consent system.
