# Tables

To add a table, use three or more hyphens (`---`) to create each column's header, and use pipes (`|`) to separate each column. For compatibility, you should also add a pipe on either end of the row.

```
| Syntax      | Description |
| ----------- | ----------- |
| Header      | Title       |
| Paragraph   | Text        |
```

The rendered output looks like this:

| Syntax | Description |
| --- | --- |
| Header | Title |
| Paragraph | Text |

Cell widths can vary, as shown below. The rendered output will look the same.

```
| Syntax | Description |
| --- | ----------- |
| Header | Title |
| Paragraph | Text |
```

> **Tip:** Creating tables with hyphens and pipes can be tedious. To speed up the process, try using the [Markdown Tables Generator](https://www.tablesgenerator.com/markdown_tables) or [AnyWayData Markdown Export](https://anywaydata.com). Build a table using the graphical interface, and then copy the generated Markdown-formatted text into your file.

### Alignment

You can align text in the columns to the left, right, or center by adding a colon (`:`) to the left, right, or on both side of the hyphens within the header row.

```
| Syntax      | Description | Test Text     |
| :---        |    :----:   |          ---: |
| Header      | Title       | Here's this   |
| Paragraph   | Text        | And more      |
```

The rendered output looks like this:

| Syntax | Description | Test Text |
| --- | --- | --- |
| Header | Title | Here’s this |
| Paragraph | Text | And more |

### Formatting Text in Tables

You can format the text within tables. For example, you can add [links](./markdown-basic-syntax-links.md), [code](https://www.markdownguide.org/basic-syntax/#code-1) (words or phrases in backticks (`` ` ``) only, not [code blocks](https://www.markdownguide.org/basic-syntax/#code-blocks)), and [emphasis](./markdown-basic-syntax-emphasis.md).

You can't use headings, blockquotes, lists, horizontal rules, images, or most HTML tags.

> **Tip:** You can use HTML to create [line breaks](https://www.markdownguide.org/hacks/#line-breaks-within-table-cells) and add [lists](https://www.markdownguide.org/hacks/#lists-within-table-cells) within table cells.

### Escaping Pipe Characters in Tables

You can display a pipe (`|`) character in a table by using its HTML character code (`&#124;`).
