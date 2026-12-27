#!/usr/bin/env node
/**
 * SVG Principal Engineer — output validator
 *
 * Usage:
 *   node validate.js <path-to-svg>
 *   cat output.svg | node validate.js
 *
 * Catches the most common SVG mistakes:
 *   - Missing viewBox
 *   - Missing accessibility (title/desc) on non-decorative SVGs
 *   - Filter without explicit region (default region clips glow)
 *   - Reference to undefined IDs (url(#foo) where #foo doesn't exist)
 *   - Animations without `dur`
 *   - Unclosed tags (basic balance check)
 *   - Wireframe leak — defs/filters/animations in something labeled "wireframe"
 *
 * Returns:
 *   exit 0 if all checks pass
 *   exit 1 with line-numbered errors if anything fails
 */

const fs = require('fs');

function readInput() {
  if (process.argv[2]) {
    return fs.readFileSync(process.argv[2], 'utf-8');
  }
  return fs.readFileSync(0, 'utf-8'); // stdin
}

function check(svg) {
  const errors = [];
  const warnings = [];

  // 1. Has viewBox?
  if (!/<svg[^>]*\bviewBox\s*=/i.test(svg)) {
    errors.push('Missing viewBox attribute on <svg> root. Always include viewBox.');
  }

  // 2. Accessibility — title and desc, OR aria-hidden="true" for decorative
  const hasTitle = /<title[\s>]/.test(svg);
  const hasDesc = /<desc[\s>]/.test(svg);
  const isDecorative = /<svg[^>]*\baria-hidden\s*=\s*["']true["']/i.test(svg);
  if (!isDecorative && (!hasTitle || !hasDesc)) {
    warnings.push('Missing <title> or <desc>. Add them as first children of <svg>, or set aria-hidden="true" if purely decorative.');
  }

  // 3. Filters with default region (no explicit x/y/width/height)
  const filterRegex = /<filter\b([^>]*)>/g;
  let m;
  while ((m = filterRegex.exec(svg)) !== null) {
    const attrs = m[1];
    const idMatch = /\bid\s*=\s*["']([^"']+)["']/.exec(attrs);
    const filterId = idMatch ? idMatch[1] : '(no id)';
    const hasRegion = /\bx\s*=/.test(attrs) && /\bwidth\s*=/.test(attrs);
    // Only warn if the filter contains a blur — that's where region matters most
    const filterBody = svg.slice(m.index, svg.indexOf('</filter>', m.index));
    const hasBlur = /<feGaussianBlur\b/.test(filterBody);
    if (hasBlur && !hasRegion) {
      warnings.push(`Filter "${filterId}" has feGaussianBlur but no explicit region. Add x="-50%" y="-50%" width="200%" height="200%" or your glow will be clipped.`);
    }
  }

  // 4. Reference to undefined IDs
  const definedIds = new Set();
  const idRegex = /\bid\s*=\s*["']([^"']+)["']/g;
  while ((m = idRegex.exec(svg)) !== null) {
    definedIds.add(m[1]);
  }
  const referencedIds = new Set();
  const refRegex = /url\(#([^)]+)\)|href\s*=\s*["']#([^"']+)["']|xlink:href\s*=\s*["']#([^"']+)["']/g;
  while ((m = refRegex.exec(svg)) !== null) {
    referencedIds.add(m[1] || m[2] || m[3]);
  }
  for (const id of referencedIds) {
    if (!definedIds.has(id)) {
      errors.push(`Reference to undefined ID: #${id}. Either define it in <defs> or fix the typo.`);
    }
  }

  // 5. Animations without dur
  const animRegex = /<(animate|animateTransform|animateMotion)\b([^>]*)>/g;
  while ((m = animRegex.exec(svg)) !== null) {
    if (!/\bdur\s*=/.test(m[2])) {
      errors.push(`<${m[1]}> without dur attribute. Specify duration like dur="0.5s".`);
    }
  }

  // 6. Basic tag balance
  const openTags = svg.match(/<(?!\/|!|\?)[a-zA-Z][a-zA-Z0-9-]*\b[^>]*?(?<!\/)>/g) || [];
  const closeTags = svg.match(/<\/[a-zA-Z][a-zA-Z0-9-]*\s*>/g) || [];
  // Self-closing tags don't need close
  // This is a fuzzy check; deep XML validation needs a real parser
  const openCount = {};
  for (const t of openTags) {
    const name = /<([a-zA-Z][a-zA-Z0-9-]*)/.exec(t)[1];
    openCount[name] = (openCount[name] || 0) + 1;
  }
  const closeCount = {};
  for (const t of closeTags) {
    const name = /<\/([a-zA-Z][a-zA-Z0-9-]*)/.exec(t)[1];
    closeCount[name] = (closeCount[name] || 0) + 1;
  }
  for (const name of Object.keys(openCount)) {
    if ((openCount[name] || 0) !== (closeCount[name] || 0)) {
      // Don't warn for known void elements
      const voids = ['use', 'image', 'rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon',
                     'path', 'animate', 'animateTransform', 'animateMotion', 'set',
                     'stop', 'feGaussianBlur', 'feOffset', 'feFlood', 'feComposite',
                     'feMergeNode', 'feColorMatrix', 'feTurbulence', 'feDisplacementMap',
                     'feSpecularLighting', 'feDistantLight', 'fePointLight', 'feDropShadow',
                     'mpath', 'tspan', 'text'];
      if (!voids.includes(name)) {
        warnings.push(`Possibly unbalanced <${name}>: ${openCount[name]} open vs ${closeCount[name] || 0} close. (Heuristic — may be a false positive.)`);
      }
    }
  }

  // 7. Wireframe leakage detection
  if (/wireframe[\s_-]*only/i.test(svg) || /WIREFRAME\s*ONLY|NOT\s*FINAL/i.test(svg)) {
    if (/<defs[\s>]/i.test(svg)) errors.push('Output is labeled WIREFRAME but contains <defs>. Wireframes must not contain defs/filters/gradients/animations.');
    if (/<filter[\s>]/i.test(svg)) errors.push('Output is labeled WIREFRAME but contains <filter>.');
    if (/<linearGradient|<radialGradient/i.test(svg)) errors.push('Output is labeled WIREFRAME but contains gradients.');
    if (/<animate/i.test(svg)) errors.push('Output is labeled WIREFRAME but contains animations.');
  }

  return { errors, warnings };
}

const svg = readInput();
const { errors, warnings } = check(svg);

if (warnings.length === 0 && errors.length === 0) {
  console.log('✅ SVG looks good — all checks passed.');
  process.exit(0);
}

if (warnings.length > 0) {
  console.log(`⚠️  ${warnings.length} warning(s):`);
  warnings.forEach((w, i) => console.log(`   ${i + 1}. ${w}`));
}

if (errors.length > 0) {
  console.log(`❌ ${errors.length} error(s):`);
  errors.forEach((e, i) => console.log(`   ${i + 1}. ${e}`));
  process.exit(1);
}

process.exit(0);
