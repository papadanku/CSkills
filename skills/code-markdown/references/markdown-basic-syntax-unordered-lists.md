# Unordered Lists

To create an unordered list, add dashes (`-`), asterisks (`*`), or plus signs (`+`) in front of line items. Indent one or more items to create a nested list.

| Markdown | HTML | Rendered Output |
| --- | --- | --- |
| `- First item`<br>`- Second item`<br>`- Third item`<br>`- Fourth item` | `<ul>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item</li>`<br>`<li>Fourth item</li>`<br>`</ul>` | - First item; - Second item; - Third item; - Fourth item |
| `* First item`<br>`* Second item`<br>`* Third item`<br>`* Fourth item` | `<ul>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item</li>`<br>`<li>Fourth item</li>`<br>`</ul>` | - First item; - Second item; - Third item; - Fourth item |
| `+ First item`<br>`+ Second item`<br>`+ Third item`<br>`+ Fourth item` | `<ul>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item</li>`<br>`<li>Fourth item</li>`<br>`</ul>` | - First item; - Second item; - Third item; - Fourth item |
| `- First item`<br>`- Second item`<br>`- Third item`<br>`- Indented item`<br>`- Indented item`<br>`- Fourth item` | `<ul>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item`<br>`<ul>`<br>`<li>Indented item</li>`<br>`<li>Indented item</li>`<br>`</ul>`<br>`</li>`<br>`<li>Fourth item</li>`<br>`</ul>` | - First item; - Second item; - Third item - Indented item; - Indented item; - Fourth item |

#### Starting Unordered List Items With Numbers

If you need to start an unordered list item with a number followed by a period, you can use a backslash (`\`) to [escape](#escaping-characters) the period.

| Markdown | HTML | Rendered Output |
| --- | --- | --- |
| `- 1968\. A great year!`<br>`- I think 1969 was second best.` | `<ul>`<br>`<li>1968. A great year!</li>`<br>`<li>I think 1969 was second best.</li>`<br>`</ul>` | - 1968. A great year!; - I think 1969 was second best. |

#### Unordered List Best Practices

Markdown applications don’t agree on how to handle different delimiters in the same list. For compatibility, don't mix and match delimiters in the same list — pick one and stick with it.

| ✅ Do this | ❌ Don't do this |
| --- | --- |
| `- First item`<br>`- Second item`<br>`- Third item`<br>`- Fourth item` | `+ First item`<br>`* Second item`<br>`- Third item`<br>`+ Fourth item` |
