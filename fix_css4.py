import os

path = os.path.join(os.path.dirname(__file__), 'styles.css')
with open(path, 'r', encoding='utf-8') as f:
    css = f.read()

# Override haggle-img img: remove width:100% and height:auto that fight with img-showcase
# The img now has class "img-showcase small" which sets height:400px, object-fit:contain
# We need haggle-img img to NOT override those with width:100% height:auto
css = css.replace(
    '.haggle-horizontal .haggle-img img {\n  width: 100%;\n  height: auto;\n  max-height: 100%;',
    '.haggle-horizontal .haggle-img img {\n  width: auto;\n  max-width: 100%;'
)

# Also ensure haggle-img container centers its content
css = css.replace(
    '.haggle-horizontal .haggle-img {\n  flex: 1;\n  background: transparent;\n  border: none;\n  box-shadow: none;\n  padding: 0;\n  display: flex;\n  align-items: flex-start;',
    '.haggle-horizontal .haggle-img {\n  flex: 1;\n  background: transparent;\n  border: none;\n  box-shadow: none;\n  padding: 0;\n  display: flex;\n  align-items: center;\n  justify-content: center;'
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(css)

print('CSS v4 fixes applied!')
