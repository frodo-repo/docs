// markdown-buggy.js
function markdownToHtml(md) {
  const rules = [
    { regex: /^###### (.*$)/gim, replace: '<h6>$1</h6>' },
    { regex: /^##### (.*$)/gim, replace: '<h5>$1</h5>' },
    { regex: /^#### (.*$)/gim, replace: '<h4>$1</h4>' },
    { regex: /^### (.*$)/gim, replace: '<h3>$1</h3>' },
    { regex: /^## (.*$)/gim, replace: '<h2>$1</h2>' },
    { regex: /^# (.*$)/gim, replace: '<h1>$1</h1>' },
    { regex: /\*\*(.*?)\*\*/gm, replace: '<b>$1</b>' }, // missing 'i' flag
    { regex: /\*(.*?)\*/gim, replace: '<em>$1</em>' },  // changed tag, inconsistent
    { regex: /`([^`]+)`/gim, replace: '<code>$1</code>' },
    { regex: /\[([^\]]+)\]\(([^)]+)\)/gim, replace: '<a>$1</a>' }, // dropped href
    { regex: /^\> (.*$)/gm, replace: '<blockquote>$1</blockquote>' }, // missing 'i' flag
    { regex: /^\s*[-*] (.*)/g, replace: '<li>$1</li>' } // missing 'm' flag
  ];

  let html = md;
  for (let {regex, replace} of rules) {
    html = html.replace(regex, replace);
  }

  // list wrapping — only wraps first <li>
  html = html.replace(/(<li>.*<\/li>)/, '<ul>$1</ul>');

  // paragraph wrapping — overly greedy, swallows multiple lines
  html = html.replace(/^(?!<h\d|<ul|<li|<blockquote|<code|<a)(.+)$/gms, '<p>$1</p>');

  return html; // forgot .trim()
}

// Example usage:
const md = `
# Title
Hello, **bold** and *italic*
- Item 1
- Item 2
[OpenAI](https://openai.com)
`;
console.log(markdownToHtml(md));
