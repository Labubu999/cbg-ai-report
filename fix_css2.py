import os

path = os.path.join(os.path.dirname(__file__), 'styles.css')
with open(path, 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Card h4: 15px -> 17px (module titles, NOT core-conclusion)
css = css.replace(
    '.card h4 {\n  font-size: 15px;',
    '.card h4 {\n  font-size: 17px;'
)

# Dash card h4: 15px -> 17px
css = css.replace(
    '.dash-card h4 {\n  font-size: 15px;',
    '.dash-card h4 {\n  font-size: 17px;'
)

# Funnel detail h4: 15px -> 17px
css = css.replace(
    '.funnel-detail h4 {\n  font-size: 15px;',
    '.funnel-detail h4 {\n  font-size: 17px;'
)

# Challenge col h3: 16px -> 18px
css = css.replace(
    '.challenge-col h3 {\n  font-size: 16px;',
    '.challenge-col h3 {\n  font-size: 18px;'
)

# Challenge item h5: 13px -> 15px
css = css.replace(
    '.challenge-item h5 {\n  font-size: 13px;',
    '.challenge-item h5 {\n  font-size: 15px;'
)

# Ask banner h4: 15px -> 17px
css = css.replace(
    '.ask-banner h4 {\n  font-size: 15px;',
    '.ask-banner h4 {\n  font-size: 17px;'
)

# Flow col h4: 15px -> 17px
css = css.replace(
    '.flow-col h4 {\n  font-size: 15px;',
    '.flow-col h4 {\n  font-size: 17px;'
)

# TOC text h3: already 22px -> 24px
css = css.replace(
    '.toc-text h3 {\n  font-size: 22px;',
    '.toc-text h3 {\n  font-size: 24px;'
)

# 2. Page 4 haggle-horizontal: tighter gap, bigger image
css = css.replace(
    '.haggle-horizontal {\n  display: flex;\n  gap: 20px;\n  align-items: center;\n}',
    '.haggle-horizontal {\n  display: flex;\n  gap: 12px;\n  align-items: center;\n}'
)
css = css.replace(
    '.haggle-horizontal .haggle-img img {\n  width: 100%;\n  height: 280px;',
    '.haggle-horizontal .haggle-img img {\n  width: 100%;\n  height: 220px;'
)

# 3. Page 8 arch image: 80% width, centered
css = css.replace(
    '.arch-header-img {\n  width: 100%;\n  max-width: 1000px;\n  height: auto;',
    '.arch-header-img {\n  width: 80%;\n  max-width: 900px;\n  height: auto;'
)

# 4. Add click-to-preview hint styles
css += """
/* ====== CLICK TO PREVIEW HINT ====== */
.click-hint-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.35);
  border-radius: 8px;
  cursor: pointer;
  z-index: 10;
  animation: hintPulse 2s ease-in-out infinite;
  pointer-events: none;
}

.click-hint-overlay .hint-icon {
  font-size: 32px;
  color: #fff;
  opacity: 0.9;
  margin-bottom: 6px;
}

.click-hint-overlay .hint-text {
  font-size: 13px;
  color: #fff;
  background: rgba(0, 0, 0, 0.5);
  padding: 4px 14px;
  border-radius: 12px;
  font-weight: 600;
  letter-spacing: 1px;
}

@keyframes hintPulse {
  0%, 100% { opacity: 0.8; }
  50% { opacity: 0.5; }
}

.click-hint-wrapper {
  position: relative;
  display: inline-block;
}
"""

with open(path, 'w', encoding='utf-8') as f:
    f.write(css)

print('CSS v2 updated successfully!')
