"""
Add click-hint-wrapper + overlay to ALL images that don't have it yet.
"""
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

hint_overlay = '''<div class="click-hint-overlay">
              <span class="hint-icon">👆</span>
              <span class="hint-text">点击预览</span>
            </div>'''

hint_overlay_indent2 = '''<div class="click-hint-overlay">
                <span class="hint-icon">👆</span>
                <span class="hint-text">点击预览</span>
              </div>'''

# ===== PAGE 4: image2.png and image5.png in .img-row =====
html = html.replace(
    '''<div class="img-row" style="margin-top:8px;">
            <img src="images/image2.png" class="img-clickable" alt="购物Agent截图1">
            <img src="images/image5.png" class="img-clickable" alt="购物Agent截图2">
          </div>''',
    '''<div class="img-row" style="margin-top:8px;">
            <div class="click-hint-wrapper">
              <img src="images/image2.png" class="img-clickable" alt="购物Agent截图1">
              ''' + hint_overlay_indent2 + '''
            </div>
            <div class="click-hint-wrapper">
              <img src="images/image5.png" class="img-clickable" alt="购物Agent截图2">
              ''' + hint_overlay_indent2 + '''
            </div>
          </div>'''
)

# ===== PAGE 5: image7.png =====
html = html.replace(
    '<img src="images/image7.png" class="img-showcase small img-clickable" alt="梦幻头条" style="margin-top:8px;">',
    '''<div class="click-hint-wrapper" style="margin-top:8px;">
            <img src="images/image7.png" class="img-showcase small img-clickable" alt="梦幻头条">
            ''' + hint_overlay + '''
          </div>'''
)

# ===== PAGE 5: image_pgc.png =====
html = html.replace(
    '<img src="images/image_pgc.png" class="img-showcase small img-clickable" alt="PGC内容AI生产" style="margin-top:8px;">',
    '''<div class="click-hint-wrapper" style="margin-top:8px;">
            <img src="images/image_pgc.png" class="img-showcase small img-clickable" alt="PGC内容AI生产">
            ''' + hint_overlay + '''
          </div>'''
)

# ===== PAGE 5: image1.png =====
html = html.replace(
    '<img src="images/image1.png" class="img-showcase small img-clickable" alt="AI答题工具" style="margin-top:8px;">',
    '''<div class="click-hint-wrapper" style="margin-top:8px;">
            <img src="images/image1.png" class="img-showcase small img-clickable" alt="AI答题工具">
            ''' + hint_overlay + '''
          </div>'''
)

# ===== PAGE 7: image20.png =====
html = html.replace(
    '<img src="images/image20.png" class="dash-img img-clickable" alt="风控自动化">',
    '''<div class="click-hint-wrapper">
            <img src="images/image20.png" class="dash-img img-clickable" alt="风控自动化">
            ''' + hint_overlay + '''
          </div>'''
)

# ===== PAGE 7: image27.png =====
html = html.replace(
    '<img src="images/image27.png" class="dash-img img-clickable" alt="绩效播报参考" style="margin-top:8px;">',
    '''<div class="click-hint-wrapper" style="margin-top:8px;">
            <img src="images/image27.png" class="dash-img img-clickable" alt="绩效播报参考">
            ''' + hint_overlay + '''
          </div>'''
)

# ===== PAGE 7: SOP gallery - image28, image29, image35 =====
html = html.replace(
    '''<div class="sop-gallery">
          <img src="images/image28.png" class="img-clickable" alt="SOP步骤1">
          <img src="images/image29.png" class="img-clickable" alt="SOP步骤2">
          <img src="images/image35.png" class="img-clickable" alt="SOP步骤3">
        </div>''',
    '''<div class="sop-gallery">
          <div class="click-hint-wrapper">
            <img src="images/image28.png" class="img-clickable" alt="SOP步骤1">
            ''' + hint_overlay + '''
          </div>
          <div class="click-hint-wrapper">
            <img src="images/image29.png" class="img-clickable" alt="SOP步骤2">
            ''' + hint_overlay + '''
          </div>
          <div class="click-hint-wrapper">
            <img src="images/image35.png" class="img-clickable" alt="SOP步骤3">
            ''' + hint_overlay + '''
          </div>
        </div>'''
)

# ===== PAGE 8: image11.png (arch) =====
html = html.replace(
    '<img src="images/image11.png" class="arch-header-img img-clickable" alt="小游戏架构总图">',
    '''<div class="click-hint-wrapper" style="display:block; width:80%; max-width:900px; margin:0 auto;">
        <img src="images/image11.png" class="arch-header-img img-clickable" alt="小游戏架构总图">
        <div class="click-hint-overlay">
          <span class="hint-icon">👆</span>
          <span class="hint-text">点击预览</span>
        </div>
      </div>'''
)

# ===== PAGE 8: game cards (image12-16) =====
for img_num, alt_text in [('12', '科举答题'), ('13', '命魂之玉模拟器'), ('14', '梦幻灵兽养成记'), ('15', '摇钱树苗'), ('16', '每日算命')]:
    old = f'<img src="images/image{img_num}.png" alt="{alt_text}">'
    new = f'''<div class="click-hint-wrapper">
              <img src="images/image{img_num}.png" alt="{alt_text}">
              <div class="click-hint-overlay">
                <span class="hint-icon">👆</span>
                <span class="hint-text">点击预览</span>
              </div>
            </div>'''
    html = html.replace(old, new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

# Count how many click-hint-wrapper we have now
count = html.count('click-hint-wrapper')
# Each wrapper has the class twice (once in opening div, once possibly in JS) - count div occurrences
div_count = html.count('<div class="click-hint-wrapper')
print(f'Total click-hint-wrapper divs: {div_count}')
print('Done! All images now have click-to-preview hints.')
