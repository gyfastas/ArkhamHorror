import json, os, re

TERMS = {
    'hand': '手牌',
    'deck': '牌组',
    'discard': '弃牌',
    'chaos bag': '混沌袋',
    'draw': '抽牌',
    'action': '行动',
    'resource': '资源',
    'health': '生命',
    'sanity': '理智',
    'horror': '恐惧',
    'damage': '伤害',
    'clue': '线索',
    'doom': '毁灭',
    'threat area': '威胁区',
    'exhaust': '横置',
    'ready': '竖置',
    'enemy': '敌人',
    'location': '地点',
    'act': '幕',
    'agenda': '议程',
    'scenario': '场景',
    'campaign': '战役',
    'investigator': '调查员',
    'skill test': '技能检定',
    'willpower': '意志',
    'intellect': '智力',
    'combat': '战斗',
    'agility': '敏捷',
    'asset': '支援',
    'event': '事件',
    'skill': '技能',
    'treachery': '诡计',
    'weakness': '弱点',
    'bless': '祝福',
    'curse': '诅咒',
}

RE_TERMS = {re.compile(r'\\b' + re.escape(k) + r'\\b', re.I): v for k, v in TERMS.items()}

def translate(text):
    if not isinstance(text, str):
        return text
    result = text
    for pattern, replacement in RE_TERMS.items():
        result = pattern.sub(replacement, result)
    return result

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\\n')

def set_nested(d, key_path, value):
    parts = key_path.split('.')
    for part in parts[:-1]:
        if part not in d:
            d[part] = {}
        d = d[part]
    d[parts[-1]] = value

def fill_missing(en_path, zh_path, missing_keys):
    en = load_json(en_path)
    zh = load_json(zh_path)
    for key in missing_keys:
        parts = key.split('.')
        src = en
        for p in parts:
            src = src[p]
        set_nested(zh, key, translate(src))
    save_json(zh_path, zh)

base = 'frontend/src/locales/en/gameBoard'
zh_base = 'frontend/src/locales/zh/gameBoard'

missing_map = {
    'create.json': ['advancedRulesConfiguration','asIfAtBehavior','asIfAtChapter1','asIfAtChapter1Description','asIfAtChapter2','asIfAtChapter2Description','bothScenarios','challengeScenariosHeading','chapter1Heading','chapter2Heading','epicMultiplayerMode','groupName','groupPlayers','imposeTimeLimit','miniCampaignDescription','miniCampaignMode','numberOfGroups','playMode','preset','preset.chapter1','preset.chapter1.description','preset.chapter1.name','preset.chapter2','preset.chapter2.description','preset.chapter2.name','presetCustom','requiresInvestigator','rulesPresets','scenarios','sideStoriesHeading','singleGroupMode','singleScenarioMode','timeLimitMinutes'],
    'game_bar.json': ['debugExportFull','debugExportScenario','fileBugPart3','playerSettings','restartScenario','rotateLayout','viewHistory','viewSettingShowOtherPlayersHands','viewSettingShowOtherPlayersHandsTitle','viewSettingSkipTriggersTitle'],
    'investigator.json': ['freeAbilitiesUnavailable'],
    'scenario.json': ['hollowed'],
    'upgrade.json': ['killed','newInvestigator','unspendableXp'],
}

for f, keys in missing_map.items():
    en_path = os.path.join(base, f)
    zh_path = os.path.join(zh_base, f)
    fill_missing(en_path, zh_path, keys)
    print(f'Filled {len(keys)} keys in {f}')

print('Done')
