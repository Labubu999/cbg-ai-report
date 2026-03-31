import os

path = os.path.join(os.path.dirname(__file__), 'styles.css')
with open(path, 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Core conclusion label: 12px -> 20px
css = css.replace(
    'font-size: 12px;\n  font-weight: 700;\n  color: var(--red);\n  text-transform: uppercase;',
    'font-size: 20px;\n  font-weight: 700;\n  color: var(--red);\n  text-transform: uppercase;'
)

# 2. Core conclusion p: 14px->15px, font-weight 500->700
css = css.replace(
    'font-size: 14px;\n  color: var(--text-dark);\n  line-height: 1.6;\n  font-weight: 500;',
    'font-size: 15px;\n  color: var(--text-dark);\n  line-height: 1.7;\n  font-weight: 700;'
)

# 3. Hide side nav
css = css.replace(
    'position: fixed;\n  left: 12px;\n  top: 50%;\n  transform: translateY(-50%);\n  z-index: 999;\n  display: flex;\n  flex-direction: column;\n  gap: 6px;',
    'display: none;'
)

# 4. TOC grid: gap 24->32, add min-height and align-content
css = css.replace(
    'gap: 24px;\n  flex: 1;\n}',
    'gap: 32px;\n  flex: 1;\n  min-height: 80vh;\n  align-content: center;\n}'
)

# 5. TOC item padding 32->40
css = css.replace(
    'padding: 32px;\n  display: flex;\n  gap: 20px;',
    'padding: 40px 36px;\n  display: flex;\n  gap: 24px;'
)

# 6. TOC text h3: 18->22
css = css.replace(
    '.toc-text h3 {\n  font-size: 18px;',
    '.toc-text h3 {\n  font-size: 22px;'
)

# 7. TOC text p: 13->16, line-height 1.5->1.7
css = css.replace(
    '.toc-text p {\n  font-size: 13px;\n  color: var(--text-mid);\n  line-height: 1.5;\n}',
    '.toc-text p {\n  font-size: 16px;\n  color: var(--text-mid);\n  line-height: 1.7;\n}'
)

# 8. TOC count: 12->14
css = css.replace(
    '.toc-text .toc-count {\n  display: inline-block;\n  background: rgba(230,0,18,0.1);\n  color: var(--red);\n  font-size: 12px;',
    '.toc-text .toc-count {\n  display: inline-block;\n  background: rgba(230,0,18,0.1);\n  color: var(--red);\n  font-size: 14px;'
)

# 9. img-showcase.small: 200->400
css = css.replace(
    '.img-showcase.small {\n  height: 200px;\n}',
    '.img-showcase.small {\n  height: 400px;\n}'
)

# 10. Arch header img: full width auto height
css = css.replace(
    '.arch-header-img {\n  width: 100%;\n  height: 300px;\n  object-fit: contain;',
    '.arch-header-img {\n  width: 100%;\n  max-width: 1000px;\n  height: auto;\n  object-fit: contain;'
)

# 11. Page 9 challenge layout: add flex:1
css = css.replace(
    '.challenge-layout {\n  display: grid;\n  grid-template-columns: 1fr 1fr;\n  gap: 24px;\n}',
    '.challenge-layout {\n  display: grid;\n  grid-template-columns: 1fr 1fr;\n  gap: 24px;\n  flex: 1;\n}'
)

# 12. Challenge item p: line-height 1.5->1.8, font 12.5->13.5
css = css.replace(
    '.challenge-item p {\n  font-size: 12.5px;\n  color: var(--text-mid);\n  line-height: 1.5;\n}',
    '.challenge-item p {\n  font-size: 13.5px;\n  color: var(--text-mid);\n  line-height: 1.8;\n}'
)

# 13. Ask banner p: 13->14, add line-height
css = css.replace(
    '.ask-banner p {\n  font-size: 13px;\n  opacity: 0.9;\n}',
    '.ask-banner p {\n  font-size: 14px;\n  line-height: 1.8;\n  opacity: 0.9;\n}'
)

# 14. Add page9 body space-between before challenge-layout
css = css.replace(
    '/* ====== PAGE 9: CHALLENGES ====== */\n.challenge-layout',
    '/* ====== PAGE 9: CHALLENGES ====== */\n#page9 .slide-body {\n  justify-content: space-between;\n}\n\n.challenge-layout'
)

# 15. Add haggle-horizontal layout for page 4
css += """
/* ====== PAGE 4: HAGGLE HORIZONTAL LAYOUT ====== */
.haggle-horizontal {
  display: flex;
  gap: 20px;
  align-items: center;
}

.haggle-horizontal .haggle-text {
  flex: 1;
}

.haggle-horizontal .haggle-img {
  flex: 1;
  max-width: 50%;
}

.haggle-horizontal .haggle-img img {
  width: 100%;
  height: 280px;
  object-fit: contain;
  background: var(--bg-light);
  border-radius: 8px;
  border: 1px solid var(--border);
  cursor: pointer;
}
"""

with open(path, 'w', encoding='utf-8') as f:
    f.write(css)

print('CSS updated successfully!')
