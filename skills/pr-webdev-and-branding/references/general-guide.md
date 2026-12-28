# Google HTML/CSS Style Guide

## General

### General Style Rules

#### Protocol

```html
<!-- Not recommended: omits the protocol -->
<script src="//ajax.googleapis.com/ajax/libs/jquery/3.4.0/jquery.min.js"></script>

<!-- Not recommended: uses HTTP -->
<script src="http://ajax.googleapis.com/ajax/libs/jquery/3.4.0/jquery.min.js"></script>
```

```html
<!-- Recommended -->
<script src="https://ajax.googleapis.com/ajax/libs/jquery/3.4.0/jquery.min.js"></script>
```

```css
/* Not recommended: omits the protocol */
@import '//fonts.googleapis.com/css?family=Open+Sans';

/* Not recommended: uses HTTP */
@import 'http://fonts.googleapis.com/css?family=Open+Sans';
```

```css
/* Recommended */
@import 'https://fonts.googleapis.com/css?family=Open+Sans';
```

### General Formatting Rules

#### Indentation

```html
<ul>
  <li>Fantastic
  <li>Great
</ul>
```

```css
.example {
  color: blue;
}
```

#### Capitalization

```html
<!-- Not recommended -->
<A HREF="/">Home</A>
```

```html
<!-- Recommended -->
<img src="google.png" alt="Google">
```

```css
/* Not recommended */
color: #E5E5E5;
```

```css
/* Recommended */
color: #e5e5e5;
```

#### Trailing Whitespace

```html
<!-- Not recommended -->
<p>What?_
```

```html
<!-- Recommended -->
<p>Yes please.
```

### General Meta Rules

#### Encoding

`<meta charset="utf-8">`

#### Action Items

`TODO`

```django
{# TODO(b/12345): Revisit centering. #}
<center>Test</center>
```
