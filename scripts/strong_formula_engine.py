#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
强公式引擎
基于"AI强公式脚本"的6步逻辑生成脚本变体
"""

import random


# 5种脚本风格
SCRIPT_STYLES = {
    "problem-question": {
        "name": "问题钩子型",
        "hook_pattern": "{pain_point}？",
        "tone": "共鸣、代入感强"
    },
    "realistic-ugc-demo": {
        "name": "真实UGC演示型",
        "hook_pattern": "没想到这个这么{benefit}",
        "tone": "真实分享、自然"
    },
    "lazy-routine": {
        "name": "懒人日常型",
        "hook_pattern": "每天{action}都很麻烦？",
        "tone": "轻松、实用"
    },
    "gift-lifestyle": {
        "name": "礼物生活方式型",
        "hook_pattern": "这个看起来{visual_quality}",
        "tone": "美好、有仪式感"
    },
    "soft-value-on-the-go": {
        "name": "便携实用型",
        "hook_pattern": "出门总是{problem}？",
        "tone": "实用、方便"
    }
}


# 6步内容逻辑（强公式核心）
STRONG_FORMULA_6_STEPS = {
    "step_1_pain_point": {
        "duration": "0.0-1.5s",
        "purpose": "展示真实痛点场景，让用户代入'这就是我'",
        "shot_type": "Close-up",
        "camera_movement": "Quick push-in",
        "emotion_stage": "共鸣痛点"
    },
    "step_2_solution": {
        "duration": "1.5-3.5s",
        "purpose": "产品作为解决方案自然出现",
        "shot_type": "Close-up",
        "camera_movement": "Fast cut",
        "emotion_stage": "解决问题"
    },
    "step_3_usage": {
        "duration": "3.5-5.8s",
        "purpose": "展示使用过程，突出简单、方便、日常",
        "shot_type": "Detail shot",
        "camera_movement": "Top-down slide",
        "emotion_stage": "使用展示"
    },
    "step_4_visual_change": {
        "duration": "5.8-7.8s",
        "purpose": "展示使用后的视觉变化（真实自然，不夸张）",
        "shot_type": "Near shot",
        "camera_movement": "Handheld",
        "emotion_stage": "效果展示"
    },
    "step_5_emotional_payoff": {
        "duration": "7.8-9.5s",
        "purpose": "放大使用后的情绪结果和生活状态变化",
        "shot_type": "Product hero",
        "camera_movement": "Slow push-in",
        "emotion_stage": "情绪高潮"
    },
    "step_6_cta": {
        "duration": "9.5-10.0s",
        "purpose": "行动引导（不写具体价格和折扣）",
        "shot_type": "Hero shot",
        "camera_movement": "Slow push-in",
        "emotion_stage": "行动引导"
    }
}


# 安全CTA库（符合合规要求）
SAFE_CTAS = [
    "Worth adding to your routine",
    "Worth trying",
    "Handy little upgrade",
    "Good one to keep on hand",
    "Proper useful",
    "Does the job nicely",
    "Worth having around",
    "Lovely little upgrade",
    "Worth a look"
]


def generate_strong_formula_variants(product_title, category, category_context, num_variants=5):
    """
    根据强公式生成多个脚本变体

    Args:
        product_title: 产品标题
        category: 品类
        category_context: 品类上下文
        num_variants: 生成变体数量

    Returns:
        list: 脚本变体列表
    """
    variants = []
    style_keys = list(SCRIPT_STYLES.keys())

    for i in range(num_variants):
        style_key = style_keys[i % len(style_keys)]
        style = SCRIPT_STYLES[style_key]

        variant = generate_single_variant(
            product_title=product_title,
            category=category,
            category_context=category_context,
            style_key=style_key,
            style=style
        )

        variants.append(variant)

    return variants


def generate_single_variant(product_title, category, category_context, style_key, style):
    """
    生成单个脚本变体

    Args:
        product_title: 产品标题
        category: 品类
        category_context: 品类上下文
        style_key: 风格键
        style: 风格配置

    Returns:
        dict: 单个脚本变体
    """
    # 选择痛点和情绪价值
    pain_point = random.choice(category_context["pain_points"])
    emotional_value = random.choice(category_context["emotional_values"])
    identity_change = category_context["identity_change"]
    safe_cta = random.choice(SAFE_CTAS)

    # 生成6个镜头
    shots = []

    # 镜头1: 痛点场景
    shot_1 = generate_shot_1_pain_point(
        pain_point=pain_point,
        category_context=category_context,
        style=style
    )
    shots.append(shot_1)

    # 镜头2: 解决方案
    shot_2 = generate_shot_2_solution(
        product_title=product_title,
        category_context=category_context
    )
    shots.append(shot_2)

    # 镜头3: 使用展示
    shot_3 = generate_shot_3_usage(
        product_title=product_title,
        category_context=category_context
    )
    shots.append(shot_3)

    # 镜头4: 视觉变化
    shot_4 = generate_shot_4_visual_change(
        product_title=product_title,
        category_context=category_context
    )
    shots.append(shot_4)

    # 镜头5: 情绪高潮
    shot_5 = generate_shot_5_emotional_payoff(
        product_title=product_title,
        category_context=category_context,
        emotional_value=emotional_value
    )
    shots.append(shot_5)

    # 镜头6: CTA
    shot_6 = generate_shot_6_cta(
        product_title=product_title,
        category_context=category_context,
        safe_cta=safe_cta
    )
    shots.append(shot_6)

    # 生成字幕和口播
    subtitles = "\n".join([shot["on_screen_text"] for shot in shots])
    voiceover = " ".join([shot["voiceover"] for shot in shots])

    # 构建变体
    variant = {
        "style_name": style_key,
        "style_description": style["name"],
        "angle": f"{pain_point} → {emotional_value}",
        "shots": shots,
        "subtitles": subtitles,
        "voiceover": voiceover,
        "ai_prompts": "",  # 稍后由 emotional_prompt_builder 填充
        "storyboard": format_storyboard(shots)
    }

    return variant


def generate_shot_1_pain_point(pain_point, category_context, style):
    """生成镜头1: 痛点场景"""
    config = STRONG_FORMULA_6_STEPS["step_1_pain_point"]

    # 根据风格调整钩子
    if "problem-question" in style.get("hook_pattern", ""):
        subtitle = f"{pain_point}？"
        voiceover = f"If you're dealing with {pain_point.lower()},"
    else:
        subtitle = f"{pain_point} again?"
        voiceover = f"When {pain_point.lower()} keeps happening,"

    return {
        "time": config["duration"],
        "shot_type": config["shot_type"],
        "action": f"{category_context['primary_scene']}上{category_context['props'][0]}等物品散落",
        "camera_movement": config["camera_movement"],
        "on_screen_text": subtitle,
        "voiceover": voiceover,
        "base_ai_prompt": f"{category_context['primary_scene']}，{category_context['props'][0]}等3-4件物品散落凌乱"
    }


def generate_shot_2_solution(product_title, category_context):
    """生成镜头2: 解决方案"""
    config = STRONG_FORMULA_6_STEPS["step_2_solution"]

    return {
        "time": config["duration"],
        "shot_type": config["shot_type"],
        "action": f"{product_title}出现",
        "camera_movement": config["camera_movement"],
        "on_screen_text": "This helps",
        "voiceover": "this sorts it.",
        "base_ai_prompt": f"{product_title}被拿到镜头前，近景特写"
    }


def generate_shot_3_usage(product_title, category_context):
    """生成镜头3: 使用展示"""
    config = STRONG_FORMULA_6_STEPS["step_3_usage"]

    return {
        "time": config["duration"],
        "shot_type": config["shot_type"],
        "action": f"展示{product_title}使用",
        "camera_movement": config["camera_movement"],
        "on_screen_text": "Everything together",
        "voiceover": "Everything's in one spot,",
        "base_ai_prompt": f"打开{product_title}，展示内部收纳结构"
    }


def generate_shot_4_visual_change(product_title, category_context):
    """生成镜头4: 视觉变化"""
    config = STRONG_FORMULA_6_STEPS["step_4_visual_change"]

    return {
        "time": config["duration"],
        "shot_type": config["shot_type"],
        "action": f"{category_context['primary_scene']}变整洁",
        "camera_movement": config["camera_movement"],
        "on_screen_text": "Way easier to find",
        "voiceover": "so grabbing what you need feels way easier.",
        "base_ai_prompt": f"{category_context['primary_scene']}变得整洁有序，{category_context['props'][0]}等物品整齐摆放"
    }


def generate_shot_5_emotional_payoff(product_title, category_context, emotional_value):
    """生成镜头5: 情绪高潮"""
    config = STRONG_FORMULA_6_STEPS["step_5_emotional_payoff"]

    return {
        "time": config["duration"],
        "shot_type": config["shot_type"],
        "action": "展示最终状态",
        "camera_movement": config["camera_movement"],
        "on_screen_text": emotional_value,
        "voiceover": f"{emotional_value}.",
        "base_ai_prompt": f"{product_title}摆放在{category_context['primary_scene']}，整体画面温馨明亮"
    }


def generate_shot_6_cta(product_title, category_context, safe_cta):
    """生成镜头6: CTA"""
    config = STRONG_FORMULA_6_STEPS["step_6_cta"]

    return {
        "time": config["duration"],
        "shot_type": config["shot_type"],
        "action": "产品特写",
        "camera_movement": config["camera_movement"],
        "on_screen_text": safe_cta,
        "voiceover": safe_cta,
        "base_ai_prompt": f"{product_title}特写镜头，画面干净简洁"
    }


def format_storyboard(shots):
    """
    格式化分镜表

    Args:
        shots: 镜头列表

    Returns:
        str: Markdown格式的分镜表
    """
    lines = [
        "| Time | Shot Type | Action | Camera Movement | On-screen Text | Voiceover |",
        "|------|-----------|--------|-----------------|----------------|-----------|"
    ]

    for shot in shots:
        line = f"| {shot['time']} | {shot['shot_type']} | {shot['action']} | {shot['camera_movement']} | {shot['on_screen_text']} | {shot['voiceover']} |"
        lines.append(line)

    return "\n".join(lines)


if __name__ == "__main__":
    # 测试
    from category_detector import detect_category, get_category_context

    product_title = "Black Makeup Bag"
    category = detect_category(product_title)
    category_context = get_category_context(category)

    variants = generate_strong_formula_variants(
        product_title=product_title,
        category=category,
        category_context=category_context,
        num_variants=2
    )

    for i, variant in enumerate(variants, 1):
        print(f"\n{'='*60}")
        print(f"变体 {i}: {variant['style_description']}")
        print(f"{'='*60}")
        print(f"\n角度: {variant['angle']}")
        print(f"\n字幕:\n{variant['subtitles']}")
        print(f"\n口播:\n{variant['voiceover']}")
