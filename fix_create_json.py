import json

with open('frontend/src/locales/zh/gameBoard/create.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

updates = {
    "advancedRulesConfiguration": "高级规则配置",
    "asIfAtBehavior": "\"视为\"行为",
    "asIfAtChapter1": "第一章规则",
    "asIfAtChapter1Description": "\"视为\"在某个地点适用于整个卡牌或能力的持续时间，包括来自其他卡牌的窗口触发。",
    "asIfAtChapter2": "第二章规则",
    "asIfAtChapter2Description": "\"视为\"在某个地点仅适用于指定的能力或行动的解析期间。其他卡牌能力和窗口触发在实际游戏状态下解析。",
    "bothScenarios": "两个场景（战役）",
    "challengeScenariosHeading": "挑战场景",
    "chapter1Heading": "第一章",
    "chapter2Heading": "第二章",
    "epicMultiplayerMode": "史诗多人模式",
    "groupName": "组名",
    "groupPlayers": "玩家",
    "imposeTimeLimit": "设置时间限制",
    "miniCampaignMode": "小型战役",
    "numberOfGroups": "组数",
    "playMode": "游戏模式",
    "presetCustom": "自定义",
    "rulesPresets": "预设",
    "scenarios": "场景",
    "sideStoriesHeading": "支线故事",
    "singleGroupMode": "单组模式",
    "singleScenarioMode": "单场场景",
    "timeLimitMinutes": "时间限制（分钟）",
    "deckRequirements": "牌组要求",
    "showingValidDecks": "显示有效牌组",
    "filterValidDecks": "筛选有效牌组",
    "randomBasicWeaknessPool": "随机基础弱点池",
    "randomBasicWeaknessPoolHelp": "将随机基础弱点限制为所选产品。留空以使用完整池。",
    "selectAll": "全选",
    "clear": "清空",
}

for k, v in updates.items():
    data[k] = v

# Handle nested preset
if 'preset' in data:
    if 'chapter1' in data['preset']:
        data['preset']['chapter1']['name'] = '第一章'
        data['preset']['chapter1']['description'] = '推荐用于第一章战役。'
    if 'chapter2' in data['preset']:
        data['preset']['chapter2']['name'] = '第二章'
        data['preset']['chapter2']['description'] = '推荐用于第二章战役。'

with open('frontend/src/locales/zh/gameBoard/create.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write('\n')

print(f'Updated {len(updates)} keys in create.json')
