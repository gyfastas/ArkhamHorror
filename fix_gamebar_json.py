import re

with open('frontend/src/locales/zh/gameBoard/game_bar.json', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Fix line 56 (index 55) - asIfRuling
lines[55] = '  "asIfRuling": "\\\"视为\\\"裁定",\n'
# Fix line 57 (index 56) - asIfRulingDescription  
lines[56] = '  "asIfRulingDescription": "在嵌套窗口检查期间切换第一章和第二章对\\\"视为\\\"效果的处理方式。这会影响游戏中的所有玩家。",\n'

with open('frontend/src/locales/zh/gameBoard/game_bar.json', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Fixed')
