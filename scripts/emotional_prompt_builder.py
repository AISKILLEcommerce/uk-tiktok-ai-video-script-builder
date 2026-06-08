#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
情绪化提示词生成器
为每个镜头添加具体的情绪、动作、表情描述，让 Seedance 2.0 生成有情绪的视频
"""

import random


# 6步逻辑对应的情绪和动作
EMOTION_LIBRARY = {
    "step_1_pain_point": {
        "facial_expressions": [
            "微微皱眉",
            "略显无奈",
            "眉头轻蹙",
            "表情困扰",
            "轻叹气的表情"
        ],
        "eye_movements": [
            "眼神在台面扫视寻找",
            "目光来回移动",
            "视线搜索",
            "眼神略显焦急"
        ],
        "hand_gestures": [
            "手在空中比划寻找的动作",
            "手指轻点台面",
            "双手摊开表示无奈",
            "手翻找物品"
        ],
        "body_language": [
            "略微前倾",
            "身体微微后仰",
            "肩膀轻耸",
            "姿态略显疲惫"
        ],
        "overall_emotion": "困扰、无奈、着急"
    },

    "step_2_solution": {
        "facial_expressions": [
            "眼睛一亮",
            "嘴角微微上扬",
            "表情期待",
            "眉毛轻扬",
            "露出兴趣的表情"
        ],
        "eye_movements": [
            "目光聚焦在产品上",
            "眼神明亮",
            "视线锁定产品",
            "眼神中透出好奇"
        ],
        "hand_gestures": [
            "手拿起产品",
            "手指轻触产品",
            "双手捧起产品",
            "手轻柔地拿起"
        ],
        "body_language": [
            "身体放松",
            "略微前倾靠近产品",
            "姿态变得轻松",
            "身体语言打开"
        ],
        "overall_emotion": "期待、好奇、兴趣"
    },

    "step_3_usage": {
        "facial_expressions": [
            "表情专注",
            "神情自然",
            "微微点头",
            "表情认真",
            "神态放松"
        ],
        "eye_movements": [
            "目光跟随手部动作",
            "视线集中在产品细节",
            "眼神专注",
            "目光仔细观察"
        ],
        "hand_gestures": [
            "手部动作流畅",
            "手指轻柔操作",
            "动作自然不刻意",
            "手势娴熟",
            "手部动作轻松"
        ],
        "body_language": [
            "姿态放松",
            "动作轻松自如",
            "身体自然",
            "整体状态舒适"
        ],
        "overall_emotion": "专注、自然、轻松"
    },

    "step_4_visual_change": {
        "facial_expressions": [
            "表情满意",
            "微笑",
            "眼神认可",
            "露出满意的笑容",
            "表情愉悦"
        ],
        "eye_movements": [
            "目光欣赏成果",
            "视线在整理好的物品间移动",
            "眼神满意地扫视",
            "目光柔和"
        ],
        "hand_gestures": [
            "手轻轻抚过整齐的物品",
            "手指轻点表示满意",
            "手势轻松",
            "手轻拍产品"
        ],
        "body_language": [
            "身体后仰欣赏",
            "姿态放松满意",
            "整体状态舒展",
            "身体语言放松"
        ],
        "overall_emotion": "满意、认可、舒适"
    },

    "step_5_emotional_payoff": {
        "facial_expressions": [
            "自信微笑",
            "表情愉悦",
            "眼神明亮自信",
            "笑容真诚",
            "表情满足"
        ],
        "eye_movements": [
            "目光从产品移向镜头",
            "眼神中透出满足感",
            "视线温暖",
            "眼神自信"
        ],
        "hand_gestures": [
            "手势轻松自然",
            "手轻拍产品表示认可",
            "手势开放",
            "手指轻触产品"
        ],
        "body_language": [
            "姿态自信",
            "整体状态放松愉悦",
            "身体语言积极",
            "姿态优雅"
        ],
        "overall_emotion": "自信、愉悦、满足"
    },

    "step_6_cta": {
        "facial_expressions": [
            "友好微笑",
            "表情真诚",
            "眼神鼓励",
            "笑容温暖",
            "表情亲切"
        ],
        "eye_movements": [
            "目光看向镜头",
            "眼神真诚",
            "视线直接",
            "眼神友好"
        ],
        "hand_gestures": [
            "手指轻点产品",
            "手势邀请",
            "拇指轻竖表示推荐",
            "手势自然指向产品"
        ],
        "body_language": [
            "姿态开放",
            "身体略微前倾",
            "整体状态友好",
            "姿态亲和"
        ],
        "overall_emotion": "友好、真诚、鼓励"
    }
}


# 光线描述库
LIGHTING_DESCRIPTIONS = [
    "柔和窗光从左侧照入",
    "自然日光从右前方照入",
    "明亮柔和的自然光",
    "温暖的窗边光线",
    "清晨柔和的自然光"
]


# 镜头运动细节
CAMERA_DETAILS = {
    "Quick push-in": "手持镜头从50cm快速推进至30cm，1.5秒内完成",
    "Fast cut": "快速切镜，节奏利落",
    "Top-down slide": "俯拍镜头缓慢下移，展示细节",
    "Handheld": "手持跟随，轻微自然抖动",
    "Slow push-in": "缓慢推进，从1米推至50cm，2.5秒内完成"
}


def add_emotional_prompts(variant, category_context):
    """
    为脚本变体添加情绪化 AI 提示词

    Args:
        variant: 脚本变体
        category_context: 品类上下文

    Returns:
        dict: 添加了情绪化提示词的变体
    """
    shots = variant["shots"]
    emotional_prompts = []

    for i, shot in enumerate(shots):
        # 确定当前是第几步
        if i == 0:
            step_key = "step_1_pain_point"
        elif i == 1:
            step_key = "step_2_solution"
        elif i == 2:
            step_key = "step_3_usage"
        elif i == 3:
            step_key = "step_4_visual_change"
        elif i == 4:
            step_key = "step_5_emotional_payoff"
        else:
            step_key = "step_6_cta"

        # 生成情绪化提示词
        emotional_prompt = build_emotional_prompt(
            step_key=step_key,
            shot=shot,
            category_context=category_context
        )

        emotional_prompts.append(f"镜头{i+1}：{emotional_prompt}")

    # 更新变体
    variant["ai_prompts"] = "\n\n".join(emotional_prompts)

    return variant


def build_emotional_prompt(step_key, shot, category_context):
    """
    构建单个镜头的情绪化提示词

    Args:
        step_key: 步骤键（step_1_pain_point 等）
        shot: 镜头信息
        category_context: 品类上下文

    Returns:
        str: 情绪化提示词
    """
    emotion = EMOTION_LIBRARY[step_key]

    # 随机选择情绪元素（避免重复）
    facial = random.choice(emotion["facial_expressions"])
    eye = random.choice(emotion["eye_movements"])
    hand = random.choice(emotion["hand_gestures"])
    body = random.choice(emotion["body_language"])
    overall = emotion["overall_emotion"]

    # 随机选择光线
    lighting = random.choice(LIGHTING_DESCRIPTIONS)

    # 获取镜头运动细节
    camera_movement = shot.get("camera_movement", "Handheld")
    camera_detail = CAMERA_DETAILS.get(camera_movement, "手持镜头，轻微抖动")

    # 获取基础提示词
    base_prompt = shot.get("base_ai_prompt", "")

    # 构建完整的情绪化提示词
    emotional_prompt = (
        f"英国女生{facial}，{eye}，{hand}，{body}，"
        f"整体情绪：{overall}。"
        f"{base_prompt}，"
        f"{lighting}，"
        f"{camera_detail}，"
        f"9:16竖屏，真实TikTok日常感。"
    )

    return emotional_prompt


def add_scene_atmosphere(prompt, step_key):
    """
    为提示词添加场景氛围

    Args:
        prompt: 原始提示词
        step_key: 步骤键

    Returns:
        str: 添加了氛围的提示词
    """
    atmospheres = {
        "step_1_pain_point": "略显凌乱的日常场景",
        "step_2_solution": "光线变得更明亮，画面聚焦",
        "step_3_usage": "动作流畅自然，光线柔和",
        "step_4_visual_change": "画面整洁有序，光线温暖",
        "step_5_emotional_payoff": "画面温馨明亮，氛围轻松愉悦",
        "step_6_cta": "画面干净简洁，光线明亮，真诚分享感"
    }

    atmosphere = atmospheres.get(step_key, "")
    if atmosphere:
        prompt = f"{prompt}，{atmosphere}"

    return prompt


if __name__ == "__main__":
    # 测试
    from category_detector import detect_category, get_category_context
    from strong_formula_engine import generate_strong_formula_variants

    product_title = "Black Makeup Bag"
    category = detect_category(product_title)
    category_context = get_category_context(category)

    variants = generate_strong_formula_variants(
        product_title=product_title,
        category=category,
        category_context=category_context,
        num_variants=1
    )

    variant = variants[0]
    variant = add_emotional_prompts(variant, category_context)

    print(f"\n{'='*60}")
    print(f"情绪化 AI 提示词")
    print(f"{'='*60}")
    print(variant["ai_prompts"])
