# Ordered Lists

To create an ordered list, add line items with numbers followed by periods. The numbers don't have to be in numerical order, but the list should start with the number one.

| Markdown | HTML | Rendered Output |
| --- | --- | --- |
| `1. First item`<br>`2. Second item`<br>`3. Third item`<br>`4. Fourth item` | `<ol>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item</li>`<br>`<li>Fourth item</li>`<br>`</ol>` | 1. First item; 2. Second item; 3. Third item; 4. Fourth item |
| `1. First item`<br>`1. Second item`<br>`1. Third item`<br>`1. Fourth item` | `<ol>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item</li>`<br>`<li>Fourth item</li>`<br>`</ol>` | 1. First item; 2. Second item; 3. Third item; 4. Fourth item |
| `1. First item`<br>`8. Second item`<br>`3. Third item`<br>`5. Fourth item` | `<ol>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item</li>`<br>`<li>Fourth item</li>`<br>`</ol>` | 1. First item; 2. Second item; 3. Third item; 4. Fourth item |
| `1. First item`<br>`2. Second item`<br>`3. Third item`<br>`1. Indented item`<br>`2. Indented item`<br>`4. Fourth item` | `<ol>`<br>`<li>First item</li>`<br>`<li>Second item</li>`<br>`<li>Third item`<br>`<ol>`<br>`<li>Indented item</li>`<br>`<li>Indented item</li>`<br>`</ol>`<br>`</li>`<br>`<li>Fourth item</li>`<br>`</ol>` | 1. First item; 2. Second item; 3. Third item 1. Indented item; 2. Indented item; 4. Fourth item |

#### Ordered List Best Practices

CommonMark and a few other lightweight markup languages let you use a parenthesis (`)`) as a delimiter (e.g., `1) First item`), but not all Markdown applications support this, so it isn’t a great option from a compatibility perspective. For compatibility, use periods only.

| ✅ Do this | ❌ Don't do this |
| --- | --- |
| `1. First item`<br>`2. Second item` | `1) First item`<br>`2) Second item` |
