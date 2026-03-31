import os

path = os.path.join(os.path.dirname(__file__), 'styles.css')
with open(path, 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Page 4: haggle-img - remove background, enlarge image
# Fix the container: transparent bg, no border/shadow
css = css.replace(
    '.haggle-horizontal .haggle-img {\n  flex: 1;',
    '.haggle-horizontal .haggle-img {\n  flex: 1;\n  background: transparent;\n  border: none;\n  box-shadow: none;\n  padding: 0;\n  display: flex;\n  align-items: flex-start;'
)

# Fix the image: enlarge to fill, remove height constraint  
css = css.replace(
    '.haggle-horizontal .haggle-img img {\n  width: 100%;\n  height: 220px;',
    '.haggle-horizontal .haggle-img img {\n  width: 100%;\n  height: auto;\n  max-height: 100%;'
)

# 2. Page 3: center images in card-img-wrap
css = css.replace(
    '.card-with-img .card-img-wrap {\n  margin-top: auto;',
    '.card-with-img .card-img-wrap {\n  margin-top: auto;\n  text-align: center;\n  display: flex;\n  justify-content: center;'
)

# Also make click-hint-wrapper not inline-block (so centering works)
css = css.replace(
    '.click-hint-wrapper {\n  position: relative;\n  display: inline-block;',
    '.click-hint-wrapper {\n  position: relative;\n  display: inline-block;\n  max-width: 100%;'
)

# 3. Page 8: arch image - ensure centered with display block + margin auto
css = css.replace(
    '.arch-header-img {\n  width: 80%;\n  max-width: 900px;\n  height: auto;',
    '.arch-header-img {\n  width: 80%;\n  max-width: 900px;\n  height: auto;\n  display: block;\n  margin: 0 auto;'
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(css)

print('CSS v3 fixes applied!')
