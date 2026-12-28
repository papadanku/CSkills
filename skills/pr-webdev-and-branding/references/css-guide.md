# CSS

## CSS Style Rules

### Class Naming

```css
/* Not recommended: meaningless */
.yee-1901 {}

/* Not recommended: presentational */
.button-green {}
.clear {}
```

```css
/* Recommended: specific */
.gallery {}
.login {}
.video {}

/* Recommended: generic */
.aux {}
.alt {}
```

### Class Name Style

```css
/* Not recommended */
.navigation {}
.atr {}
```

```css
/* Recommended */
.nav {}
.author {}
```

### Class Name Delimiters

```css
/* Not recommended: does not separate the words “demo” and “image” */
.demoimage {}

/* Not recommended: uses underscore instead of hyphen */
.error_status {}
```

```css
/* Recommended */
.video-id {}
.ads-sample {}
```

### Prefixes

```css
.adw-help {} /* AdWords */
.maia-note {} /* Maia */
```

### Type Selectors

```css
/* Not recommended */
ul.example {}
div.error {}
```

```css
/* Recommended */
.example {}
.error {}
```

### ID Selectors

```css
/* Not recommended */
#example {}
```

```css
/* Recommended */
.example {}
```

### Shorthand Properties

```css
/* Not recommended */
border-top-style: none;
font-family: palatino, georgia, serif;
font-size: 100%;
line-height: 1.6;
padding-bottom: 2em;
padding-left: 1em;
padding-right: 1em;
padding-top: 0;
```

```css
/* Recommended */
border-top: 0;
font: 100%/1.6 palatino, georgia, serif;
padding: 0 1em 2em;
```

### 0 and Units

```css
flex: 0px; /* This flex-basis component requires a unit. */
flex: 1 1 0px; /* Not ambiguous without the unit, but needed in IE11. */
margin: 0;
padding: 0;
```

### Leading 0s

```css
font-size: 0.8em;
```

### Hexadecimal Notation

```css
/* Not recommended */
color: #eebbcc;
```

```css
/* Recommended */
color: #ebc;
```

### Important Declarations

```css
/* Not recommended */
.example {
  font-weight: bold !important;
}
```

```css
/* Recommended */
.example {
  font-weight: bold;
}
```

## CSS Formatting Rules

### Declaration Order

```css
background: fuchsia;
border: 1px solid;
-moz-border-radius: 4px;
-webkit-border-radius: 4px;
border-radius: 4px;
color: black;
text-align: center;
text-indent: 2em;
```

### Block Content Indentation

```css
@media screen, projection {

  html {
    background: #fff;
    color: #444;
  }

}
```

### Declaration Stops

```css
/* Not recommended */
.test {
  display: block;
  height: 100px
}
```

```css
/* Recommended */
.test {
  display: block;
  height: 100px;
}
```

### Property Name Stops

```css
/* Not recommended */
h3 {
  font-weight:bold;
}
```

```css
/* Recommended */
h3 {
  font-weight: bold;
}
```

### Declaration Block Separation

```css
/* Not recommended: missing space */
.video{
  margin-top: 1em;
}

/* Not recommended: unnecessary line break */
.video
{
  margin-top: 1em;
}
```

```css
/* Recommended */
.video {
  margin-top: 1em;
}
```

### Selector and Declaration Separation

```css
/* Not recommended */
a:focus, a:active {
  position: relative; top: 1px;
}
```

```css
/* Recommended */
h1,
h2,
h3 {
  font-weight: normal;
  line-height: 1.2;
}
```

### Rule Separation

```css
html {
  background: #fff;
}

body {
  margin: auto;
  width: 50%;
}
```

### CSS Quotation Marks

```css
/* Not recommended */
@import url("https://www.google.com/css/maia.css");

html {
  font-family: "open sans", arial, sans-serif;
}
```

```css
/* Recommended */
@import url(https://www.google.com/css/maia.css);

html {
  font-family: 'open sans', arial, sans-serif;
}
```

## CSS Meta Rules

### Section Comments

```css
/* Header */

.adw-header {}

/* Footer */

.adw-footer {}

/* Gallery */

.adw-gallery {}
```
