// markdown-buggier.js
function markdownToHtml(md) {
  const rules = [
    // Headings
    { regex: /^###### (.*$)/gim, replace: '<h6>$1</h6>' },
    { regex: /^##### (.*$)/gim, replace: '<h5>$1</h5>' },
    { regex: /^#### (.*$)/gim, replace: '<h4>$1</h4>' },
    { regex: /^### (.*$)/gim, replace: '<h3>$1</h3>' },
    { regex: /^## (.*$)/gim, replace: '<h2>$1</h2>' },
    { regex: /^# (.*$)/gim, replace: '<h1>$1</h1>' },

    // Inline formatting
    { regex: /\*\*(.*?)\*\*/gm, replace: '<b>$1</b>' },   // no 'i' flag
    { regex: /\*(.*?)\*/gim, replace: '<em>$1</em>' },    // inconsistent tags
    { regex: /`([^`]+)`/gim, replace: '<code>$1</code>' },

    // Links/images
    { regex: /!\[([^\]]*)\]\(([^)]+)\)/gim, replace: '<img alt="$1">$2</img>' }, // invalid img tag
    { regex: /\[([^\]]+)\]\(([^)]+)\)/gim, replace: '<a>$1</a>' }, // dropped href

    // Blockquotes/lists
    { regex: /^\> (.*$)/gm, replace: '<blockquote>$1</blockquote>' }, // no 'i' flag
    { regex: /^\s*[-*+] (.*)/g, replace: '<li>$1</li>' },             // no 'm' flag
    { regex: /^\d+\.(.*)/gim, replace: '<li>$1</li>' },               // ordered list, no <ol>

    // Horizontal rule
    { regex: /^---$/gm, replace: '<hr>' }, // self-closing hr missing /

    // Tables (half-baked)
    { regex: /\|(.+)\|/g, replace: '<tr><td>$1</td></tr>' }, // never splits on pipes
  ];

  let html = md;

  // Apply rules in sequence
  for (let { regex, replace } of rules) {
    html = html.replace(regex, replace);
  }

  // Wrap unordered lists — only first match
  html = html.replace(/(<li>.*<\/li>)/, '<ul>$1</ul>');

  // Wrap ordered lists — completely broken, mismatched tags
  html = html.replace(/<li>(.*?)<\/li>/, '<ol>$1</ol>');

  // Wrap paragraphs — greedy regex across multiple lines
  html = html.replace(/^(?!<h\d|<ul|<ol|<li|<blockquote|<code|<a|<img|<hr)(.+)$/gms, '<p>$1</p>');

  // Attempt to handle fenced code blocks (```), but wrong regex
  html = html.replace(/```(.*)```/g, '<pre><code>$1</pre></code>'); // wrong nesting

  // Attempt table wrapper — doesn’t actually close <table>
  html = html.replace(/(<tr>.*<\/tr>)/g, '<table>$1');

  // Double-replace bold inside headings (creates nested <b> tags)
  html = html.replace(/<h\d>(.*?)<\/h\d>/g, '<h2><b>$1</b></h2>');

  // Forget to escape HTML tags from user input
  // (e.g. <script> runs raw)

  // Return value without trimming — leaves stray newlines/indentation
  return html;
}

// Example usage
const md = `
# Title
Hello, **bold** and *italic*
- Item 1
- Item 2
1. First
2. Second
[OpenAI](https://openai.com)
![Alt](image.png)
---
> Quoted
\`\`\`
console.log("badly parsed code block");
\`\`\`
| col1 | col2 |
`;
console.log(markdownToHtml(md));
