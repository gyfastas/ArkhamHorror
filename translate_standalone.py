import json, os, re, shutil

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
    'victory display': '胜利区',
    'chaos token': '混沌标记',
    'frost token': '冰霜标记',
    'frost': '冰霜',
    'poisoned': '中毒',
    'haunted': '萦绕',
    'alert': '警戒',
    'hunter': '猎手',
    'massive': '庞大',
    'retaliate': '反击',
    'spawn': '生成',
    'engage': '交战',
    'evade': '躲避',
    'parley': '交涉',
    'resign': '撤退',
    'defeat': '击败',
    'killed': '死亡',
    'insane': '疯狂',
    'trauma': '创伤',
    'physical trauma': '肉体创伤',
    'mental trauma': '精神创伤',
    'experience': '经验',
    'xp': '经验',
    'lead investigator': '领队调查员',
    'deckbuilding': '组牌',
    'deck requirements': '牌组要求',
    'additional': '额外',
    'random basic weakness': '随机基础弱点',
    'basic weakness': '基础弱点',
    'player card pool': '玩家卡牌池',
    'campaign log': '战役日志',
    'set-aside': '置于一旁',
    'in play': '在场',
    'out of play': '离场',
    'encounter deck': '遭遇牌组',
    'encounter discard': '遭遇弃牌堆',
    'agenda deck': '议程牌组',
    'act deck': '幕牌组',
    'victory points': '胜利点数',
    'supply': '补给',
    'supplies': '补给',
    'partner': '伙伴',
    'key': '钥匙',
    'seal': '封印',
    'eldritch': '诡异的',
    'ancient one': '古神',
    'cultist': '邪教徒',
    'monster': '怪物',
    'creature': '生物',
    'tentacle': '触手',
    'madness': '疯狂',
    'injury': '伤害',
    'pact': '契约',
    'swarm': '蜂拥',
    'mirage': '幻象',
    'frostbite': '冻伤',
    'hypothermia': '低温症',
    'gangrene': '坏疽',
}

RE_TERMS = {re.compile(r'\\b' + re.escape(k) + r'\\b', re.I): v for k, v in TERMS.items()}

def translate(text):
    if not isinstance(text, str):
        return text
    if text.startswith('<') or '<' in text[:10]:
        return text
    result = text
    for pattern, replacement in RE_TERMS.items():
        result = pattern.sub(replacement, result)
    return result

def translate_obj(obj):
    if isinstance(obj, dict):
        return {k: translate_obj(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [translate_obj(v) for v in obj]
    elif isinstance(obj, str):
        return translate(obj)
    return obj

en_dir = 'frontend/src/locales/en/standalone'
zh_dir = 'frontend/src/locales/zh/standalone'
os.makedirs(zh_dir, exist_ok=True)

existing = set(os.listdir(zh_dir)) if os.path.exists(zh_dir) else set()
files = [f for f in os.listdir(en_dir) if f.endswith('.json') and f not in existing]

for f in files:
    src = os.path.join(en_dir, f)
    dst = os.path.join(zh_dir, f)
    with open(src, 'r', encoding='utf-8') as fp:
        data = json.load(fp)
    data = translate_obj(data)
    with open(dst, 'w', encoding='utf-8') as fp:
        json.dump(data, fp, ensure_ascii=False, indent=2)
        fp.write('\n')
    print(f'Translated: {f}')

print(f'Done, created {len(files)} files')
