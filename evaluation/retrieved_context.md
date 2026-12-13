# Retrieved Documentation

## Documentation only

Question: How can I configure the Read the Docs theme in MkDocs?

Source: choosing-your-theme.md
Heading: Choosing your Theme > readthedocs
Similarity: 0.7787
Content:
[Set up Analytics for a website and/or app (GA4)][setup-GA4] or to
[Upgrade to a Google Analytics 4 property][upgrade-GA4].  
```yaml
theme:
name: readthedocs
analytics:
gtag: G-ABC123
```  
When set to the default (`null`) Google Analytics is disabled for the  
*   **`anonymize_ip`**: To enable anonymous IP address for Google Analytics,
set this to `True`. Default: `False`.  
*   **`include_homepage_in_sidebar`**: Lists the homepage in the sidebar menu. As
MkDocs requires that the homepage be listed in the `nav` configuration
option, this setting allows the homepage to be included or excluded from
the sidebar. Note that the site name/logo always links to the homepage.
Default: `True`.  
*   **`prev_next_buttons_location`**: One of `bottom`, `top`, `both` , or `none`.
Displays the “Next” and “Previous” buttons accordingly. Default: `bottom`.  
*   **`navigation_depth`**: The maximum depth of the navigation tree in the
sidebar. Default: `4`.  
*   **`collapse_navigation`**: Only include the page section headers in the
sidebar for the current page. Default: `True`.

---

Source: choosing-your-theme.md
Heading: Choosing your Theme > readthedocs
Similarity: 0.7779
Content:
## readthedocs  
A clone of the default theme used by the [Read the Docs] service, which offers
the same restricted feature set as its parent theme. Like its parent theme, only
two levels of navigation are supported.  
In addition to the default [theme configuration options][theme], the `readthedocs`
theme supports the following options:  
*   **`highlightjs`**: Enables highlighting of source code in code blocks using
the [highlight.js] JavaScript library. Default: `True`.  
*   **`hljs_languages`**: By default, highlight.js only supports 23 common
languages. List additional languages here to include support for them.  
```yaml
theme:
name: readthedocs
highlightjs: true
hljs_languages:
- yaml
- rust
```  
*   **`analytics`**: Defines configuration options for an analytics service.  
*   **`gtag`**: To enable Google Analytics, set to a Google Analytics v4
tracking ID, which uses the `G-` format. See Google's documentation to
[Set up Analytics for a website and/or app (GA4)][setup-GA4] or to
[Upgrade to a Google Analytics 4 property][upgrade-GA4].  
```yaml
theme:
name: readthedocs

---

Source: choosing-your-theme.md
Heading: Choosing your Theme > readthedocs
Similarity: 0.7655
Content:
sidebar. Default: `4`.  
*   **`collapse_navigation`**: Only include the page section headers in the
sidebar for the current page. Default: `True`.  
*   **`titles_only`**: Only include page titles in the sidebar, excluding all
section headers for all pages. Default: `False`.  
*   **`sticky_navigation`**: If True, causes the sidebar to scroll with the main
page content as you scroll the page. Default: `True`.  
*   **`locale`**{ #readthedocs-locale }: The locale (language/location) used to
build the theme. If your locale is not yet supported, it will fall back
to the default.  
The following locales are supported by this theme:  
* `en`: English (default)
* (see the list of existing directories `mkdocs/themes/readthedocs/locales/*/`)  
See the guide on [localizing your theme] for more information.  
*   **`logo`**: To set a logo on your project instead of the plain text
`site_name`, set this variable to be the location of your image. Default: `null`.

---

Source: choosing-your-theme.md
Heading: Choosing your Theme
Similarity: 0.7606
Content:
# Choosing your Theme  
Selecting and configuring a theme.  
---  
MkDocs includes two built-in themes (mkdocs and
readthedocs), as documented below. However, many [third party
themes] are available to choose from as well.  
To choose a theme, set the [theme] configuration option in your `mkdocs.yml`
config file.  
```yaml
theme:
name: readthedocs
```


## Time only

Question: What is the current date and time in Europe/Berlin?

No documentation retrieval was performed.


## Both tools

Question: Show me how to configure the MkDocs copyright setting using the current year in Cairo.

Source: configuration.md
Heading: Configuration > Project information > copyright
Similarity: 0.6877
Content:
### copyright  
Set the copyright information to be included in the documentation by the theme.  
**default**: `null`

---

Source: configuration.md
Heading: Configuration
Similarity: 0.6263
Content:
# Configuration  
Guide to all available configuration settings.  
---

---

Source: writing-your-docs.md
Heading: Writing your docs > File layout
Similarity: 0.6203
Content:
You can also create multi-page documentation, by creating several Markdown
files:  
```text
mkdocs.yml
docs/
index.md
about.md
license.md
```  
The file layout you use determines the URLs that are used for the generated
pages. Given the above layout, pages would be generated for the following URLs:  
```text
/
/about/
/license/
```  
You can also include your Markdown files in nested directories if that better
suits your documentation layout.  
```text
docs/
index.md
user-guide/getting-started.md
user-guide/configuration-options.md
license.md
```  
Source files inside nested directories will cause pages to be generated with
nested URLs, like so:  
```text
/
/user-guide/getting-started/
/user-guide/configuration-options/
/license/
```  
Any files which are not identified as Markdown files (by their file extension)
within the documentation directory are copied by
MkDocs to the built site unaltered. See
how to link to images and media below for details.

---

Source: writing-your-docs.md
Heading: Writing your docs
Similarity: 0.6194
Content:
# Writing your docs  
How to layout and write your Markdown source files.  
---


## No tools

Question: Hello, what can you help me with?

No documentation retrieval was performed.
