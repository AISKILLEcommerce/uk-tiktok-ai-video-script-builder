#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
品类识别器
自动识别产品品类并返回品类特定的场景、道具、痛点
"""

import json
from pathlib import Path


# 品类关键词映射
CATEGORY_KEYWORDS = {
    "beauty-organiser": [
        "makeup", "化妆", "beauty", "brush", "刷", "cosmetic", "bag", "包",
        "organiser", "organizer", "收纳", "vanity", "梳妆"
    ],
    "kitchen-gadget": [
        "kitchen", "厨房", "cook", "烹饪", "peeler", "削", "knife", "刀",
        "cutter", "切", "grater", "磨", "gadget", "用具"
    ],
    "home-storage": [
        "storage", "收纳", "organizer", "整理", "box", "盒", "container", "容器",
        "rack", "架", "holder", "支架", "drawer", "抽屉"
    ],
    "tech-accessory": [
        "cable", "线", "charger", "充电", "phone", "手机", "stand", "支架",
        "holder", "夹", "tech", "科技", "usb", "wireless", "无线"
    ],
    "fitness-gear": [
        "fitness", "健身", "yoga", "瑜伽", "sport", "运动", "gym", "workout",
        "exercise", "锻炼", "resistance", "阻力", "band", "带"
    ],
    "pet-supplies": [
        "pet", "宠物", "dog", "狗", "cat", "猫", "leash", "牵引", "toy", "玩具",
        "bowl", "碗", "collar", "项圈"
    ],
    "baby-care": [
        "baby", "婴儿", "infant", "宝宝", "diaper", "尿布", "bottle", "奶瓶",
        "pacifier", "奶嘴", "bib", "围嘴"
    ],
    "office-supplies": [
        "office", "办公", "pen", "笔", "notebook", "笔记本", "desk", "桌",
        "stationery", "文具", "organizer", "整理"
    ],
    "cleaning-tool": [
        "clean", "清洁", "mop", "拖把", "brush", "刷", "sponge", "海绵",
        "cloth", "布", "duster", "掸子"
    ],
    "car-accessory": [
        "car", "汽车", "vehicle", "车", "dashboard", "仪表盘", "seat", "座椅",
        "windshield", "挡风玻璃", "mount", "支架"
    ],
    "diy-tool": [
        "tool", "工具", "drill", "钻", "level", "水平", "laser", "激光",
        "measure", "测量", "screwdriver", "螺丝刀", "hammer", "锤子",
        "tape", "卷尺", "magnetic", "磁吸", "diy", "装修", "repair", "维修"
    ]
}


# 品类场景映射
CATEGORY_CONTEXTS = {
    "beauty-organiser": {
        "primary_scene": "卧室梳妆台",
        "secondary_scenes": ["浴室洗手台", "手提包内部", "旅行箱旁"],
        "props": ["化妆刷", "口红", "粉饼", "眼影盘"],
        "surfaces": ["白色木质梳妆台", "大理石台面", "玻璃桌面"],
        "pain_points": [
            "化妆品散落凌乱",
            "早晨找不到需要的工具",
            "出门前手忙脚乱",
            "旅行时美妆品难收纳"
        ],
        "emotional_values": [
            "整个人都更有条理了",
            "出门前不再焦虑",
            "感觉更精致更会生活",
            "送礼也很有面子"
        ],
        "identity_change": "从随便出门的人，变成看起来精致、会生活的女生"
    },

    "kitchen-gadget": {
        "primary_scene": "厨房操作台",
        "secondary_scenes": ["餐桌", "厨房水槽旁", "冰箱旁"],
        "props": ["食材", "碗碟", "砧板", "厨具"],
        "surfaces": ["大理石台面", "木质砧板", "不锈钢台面"],
        "pain_points": [
            "厨房操作效率低",
            "食材处理费时费力",
            "清洁麻烦",
            "收纳占空间"
        ],
        "emotional_values": [
            "做饭不再是负担",
            "厨房时光更享受",
            "家人都夸你会做饭",
            "像个会生活的人"
        ],
        "identity_change": "从应付做饭的人，变成享受烹饪、会生活的人"
    },

    "home-storage": {
        "primary_scene": "客厅茶几",
        "secondary_scenes": ["卧室床头柜", "书桌", "玄关柜"],
        "props": ["遥控器", "钥匙", "文具", "杂物"],
        "surfaces": ["木质桌面", "玻璃茶几", "白色柜面"],
        "pain_points": [
            "小物件到处乱放",
            "找东西浪费时间",
            "空间显得杂乱",
            "收纳没有章法"
        ],
        "emotional_values": [
            "家里看起来更整洁",
            "找东西不再焦虑",
            "生活更有掌控感",
            "朋友来都夸你会收纳"
        ],
        "identity_change": "从东西乱放的人，变成有条理、会收纳的人"
    },

    "tech-accessory": {
        "primary_scene": "书桌工作区",
        "secondary_scenes": ["沙发", "床头", "背包内"],
        "props": ["手机", "充电线", "耳机", "笔记本电脑"],
        "surfaces": ["木质书桌", "白色桌面", "黑色鼠标垫"],
        "pain_points": [
            "充电线缠绕打结",
            "设备保护不足",
            "携带不便",
            "桌面线材凌乱"
        ],
        "emotional_values": [
            "桌面更专业",
            "工作更有效率感",
            "数码生活更有品质",
            "像个懂科技的人"
        ],
        "identity_change": "从桌面凌乱的人，变成工作有序、有品质感的人"
    },

    "fitness-gear": {
        "primary_scene": "家中运动区或健身房",
        "secondary_scenes": ["运动包旁", "瑜伽垫上", "户外公园"],
        "props": ["水杯", "毛巾", "手机", "运动鞋"],
        "surfaces": ["瑜伽垫", "木地板", "健身房地面"],
        "pain_points": [
            "运动装备携带不便",
            "健身效率不高",
            "运动后收纳麻烦",
            "装备占用空间"
        ],
        "emotional_values": [
            "运动更有动力",
            "健身更专业",
            "身材管理更有信心",
            "像个热爱运动的人"
        ],
        "identity_change": "从偶尔运动的人，变成热爱健身、自律的人"
    },

    "pet-supplies": {
        "primary_scene": "客厅地面或宠物活动区",
        "secondary_scenes": ["阳台", "卧室角落", "户外草地"],
        "props": ["宠物玩具", "食盆", "牵引绳", "宠物"],
        "surfaces": ["木地板", "地毯", "瓷砖地面"],
        "pain_points": [
            "宠物用品散落",
            "遛狗出门准备麻烦",
            "宠物玩具收纳难",
            "清洁不便"
        ],
        "emotional_values": [
            "宠物更开心",
            "养宠更轻松",
            "像个负责任的铲屎官",
            "和宠物关系更亲密"
        ],
        "identity_change": "从随便养宠的人，变成细心负责的宠物家长"
    },

    "baby-care": {
        "primary_scene": "婴儿房或育儿区",
        "secondary_scenes": ["客厅沙发旁", "卧室床边", "妈咪包内"],
        "props": ["奶瓶", "尿布", "玩具", "婴儿用品"],
        "surfaces": ["婴儿床旁桌面", "换尿布台", "柔软地毯"],
        "pain_points": [
            "婴儿用品找不到",
            "外出带娃东西太多",
            "夜间喂奶手忙脚乱",
            "换尿布区域凌乱"
        ],
        "emotional_values": [
            "带娃更从容",
            "宝宝更舒适",
            "像个有经验的妈妈",
            "育儿更有信心"
        ],
        "identity_change": "从手忙脚乱的新手父母，变成从容淡定的育儿达人"
    },

    "office-supplies": {
        "primary_scene": "办公桌",
        "secondary_scenes": ["书架旁", "会议桌", "笔记本电脑旁"],
        "props": ["笔", "笔记本", "文件", "咖啡杯"],
        "surfaces": ["木质办公桌", "白色桌面", "玻璃桌面"],
        "pain_points": [
            "办公桌面杂乱",
            "文具找不到",
            "工作效率受影响",
            "桌面空间不够"
        ],
        "emotional_values": [
            "工作更专注",
            "桌面更专业",
            "效率更高",
            "像个有条理的职场人"
        ],
        "identity_change": "从桌面凌乱的人，变成高效有序的职场精英"
    },

    "cleaning-tool": {
        "primary_scene": "客厅或厨房",
        "secondary_scenes": ["浴室", "阳台", "储物间"],
        "props": ["清洁剂", "抹布", "水桶", "扫帚"],
        "surfaces": ["地板", "台面", "玻璃"],
        "pain_points": [
            "清洁费时费力",
            "清洁工具不好用",
            "清洁后不够干净",
            "清洁工具收纳麻烦"
        ],
        "emotional_values": [
            "家里更干净",
            "清洁更轻松",
            "像个爱干净的人",
            "家人更舒适"
        ],
        "identity_change": "从应付清洁的人，变成享受整洁、爱家的人"
    },

    "car-accessory": {
        "primary_scene": "汽车内部",
        "secondary_scenes": ["驾驶座", "副驾驶", "后座"],
        "props": ["手机", "水杯", "钥匙", "墨镜"],
        "surfaces": ["仪表盘", "中控台", "座椅"],
        "pain_points": [
            "车内物品乱放",
            "开车时不方便",
            "车内显得杂乱",
            "找东西不方便"
        ],
        "emotional_values": [
            "开车更舒适",
            "车内更整洁",
            "像个爱车的人",
            "驾驶更安全"
        ],
        "identity_change": "从随便用车的人，变成爱车、懂车的车主"
    },

    "diy-tool": {
        "primary_scene": "家中墙面或工作台",
        "secondary_scenes": ["客厅墙面", "卧室", "车库工作台", "户外装修现场"],
        "props": ["画框", "置物架", "螺丝", "钉子", "工具箱"],
        "surfaces": ["白色墙面", "木质工作台", "水泥墙"],
        "pain_points": [
            "挂画框总是歪的",
            "装置物架不水平",
            "测量不准确浪费时间",
            "DIY装修效果不专业"
        ],
        "emotional_values": [
            "装修效果更专业",
            "DIY更有成就感",
            "家人都夸你手巧",
            "像个会动手的人"
        ],
        "identity_change": "从手忙脚乱的DIY新手，变成专业靠谱的居家达人"
    }
}


def detect_category(product_title, product_image_path=None):
    """
    识别产品品类

    Args:
        product_title: 产品标题
        product_image_path: 产品图片路径（可选，暂未使用）

    Returns:
        str: 品类名称
    """
    title_lower = product_title.lower()

    # 计算每个品类的匹配分数
    scores = {}
    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in title_lower)
        if score > 0:
            scores[category] = score

    # 返回得分最高的品类
    if scores:
        best_category = max(scores.items(), key=lambda x: x[1])[0]
        return best_category

    # 默认返回通用品类
    return "home-storage"


def get_category_context(category):
    """
    获取品类上下文信息

    Args:
        category: 品类名称

    Returns:
        dict: 品类上下文
    """
    return CATEGORY_CONTEXTS.get(category, CATEGORY_CONTEXTS["home-storage"])


def adapt_text_to_category(text, category):
    """
    将文本中的通用场景词适配到具体品类

    Args:
        text: 原始文本
        category: 品类名称

    Returns:
        str: 适配后的文本
    """
    context = get_category_context(category)

    # 替换场景
    text = text.replace("梳妆台", context["primary_scene"])
    text = text.replace("卧室", context["primary_scene"].split("卧室")[-1] if "卧室" in context["primary_scene"] else "室内")

    # 替换道具
    text = text.replace("美容小物", context["props"][0] + "等物品")
    text = text.replace("化妆品", context["props"][0] + "、" + context["props"][1])

    return text


if __name__ == "__main__":
    # 测试
    test_products = [
        "Black Makeup Bag",
        "Kitchen Peeler Set",
        "Cable Organizer",
        "Yoga Mat",
        "Pet Toy Storage"
    ]

    for product in test_products:
        category = detect_category(product)
        context = get_category_context(category)
        print(f"\n产品: {product}")
        print(f"品类: {category}")
        print(f"主场景: {context['primary_scene']}")
        print(f"核心痛点: {context['pain_points'][0]}")
