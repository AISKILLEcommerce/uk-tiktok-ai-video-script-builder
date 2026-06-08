#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seedance 2.0 优化器
针对 Seedance 2.0 的特性优化提示词
"""

import re


# Seedance 2.0 优化规则
SEEDANCE_OPTIMIZATION_RULES = {
    # 距离具体化
    "distance": {
        "近景特写": "30cm距离",
        "近景": "50cm距离",
        "中景": "1米距离",
        "特写": "20cm距离"
    },

    # 物品数量具体化
    "quantity": {
        "一些": "3-4件",
        "几个": "3-5个",
        "多个": "4-6个",
        "少量": "2-3件"
    },

    # 材质具体化
    "material": {
        "木质": "浅色木质",
        "金属": "哑光金属",
        "塑料": "磨砂塑料",
        "玻璃": "透明玻璃"
    }
}


# 必需元素检查清单
REQUIRED_ELEMENTS = [
    "9:16",           # 画幅比例
    "光",             # 光源描述
    "cm|米",          # 距离描述
    "英国|UK"         # 地域特征
]


def optimize_for_seedance(variant, product_title):
    """
    优化脚本变体为 Seedance 2.0 格式

    Args:
        variant: 脚本变体
        product_title: 产品标题

    Returns:
        dict: 优化后的变体
    """
    ai_prompts = variant.get("ai_prompts", "")

    # 分割成单个镜头提示词
    prompt_lines = ai_prompts.split("\n\n")

    optimized_prompts = []
    for line in prompt_lines:
        if line.strip():
            optimized = optimize_single_prompt(line, product_title)
            optimized_prompts.append(optimized)

    # 更新变体
    variant["ai_prompts"] = "\n\n".join(optimized_prompts)

    return variant


def optimize_single_prompt(prompt, product_title):
    """
    优化单个提示词

    Args:
        prompt: 原始提示词
        product_title: 产品标题

    Returns:
        str: 优化后的提示词
    """
    # 1. 应用距离具体化
    for vague, specific in SEEDANCE_OPTIMIZATION_RULES["distance"].items():
        prompt = prompt.replace(vague, specific)

    # 2. 应用数量具体化
    for vague, specific in SEEDANCE_OPTIMIZATION_RULES["quantity"].items():
        prompt = prompt.replace(vague, specific)

    # 3. 应用材质具体化
    for vague, specific in SEEDANCE_OPTIMIZATION_RULES["material"].items():
        if vague in prompt and specific not in prompt:
            prompt = prompt.replace(vague, specific)

    # 4. 确保包含产品名称
    if product_title not in prompt and "{product" not in prompt:
        # 如果提示词中没有产品名，尝试智能插入
        if "产品" in prompt:
            prompt = prompt.replace("产品", product_title)

    # 5. 检查必需元素
    prompt = ensure_required_elements(prompt)

    # 6. 优化模糊词汇
    prompt = replace_vague_terms(prompt)

    return prompt


def ensure_required_elements(prompt):
    """
    确保提示词包含所有必需元素

    Args:
        prompt: 原始提示词

    Returns:
        str: 补充了必需元素的提示词
    """
    # 检查画幅比例
    if "9:16" not in prompt:
        prompt = f"{prompt}，9:16竖屏"

    # 检查光源
    if not any(word in prompt for word in ["光", "照", "亮"]):
        prompt = prompt.replace("，9:16", "，柔和自然光，9:16")

    # 检查距离
    if not re.search(r"\d+cm|米", prompt):
        # 根据镜头类型添加距离
        if "特写" in prompt or "近景" in prompt:
            prompt = prompt.replace("特写", "特写(30cm距离)")
            prompt = prompt.replace("近景", "近景(50cm距离)")

    # 检查地域特征
    if "英国" not in prompt and "UK" not in prompt:
        if "女生" in prompt:
            prompt = prompt.replace("女生", "英国女生")
        elif "卧室" in prompt or "梳妆台" in prompt:
            prompt = prompt.replace("卧室", "英国卧室")

    return prompt


def replace_vague_terms(prompt):
    """
    替换模糊词汇为具体描述

    Args:
        prompt: 原始提示词

    Returns:
        str: 替换后的提示词
    """
    replacements = {
        # 模糊的情绪词 → 具体的视觉描述
        "真实生活感": "手持镜头，轻微自然抖动",
        "TikTok氛围": "快节奏切镜，真实日常感",
        "种草感": "真诚分享感，自然不做作",

        # 模糊的动作词 → 具体的动作描述
        "展示": "手拿起并旋转展示",
        "打开": "手指轻柔地打开",
        "拿起": "手自然地拿起",

        # 模糊的场景词 → 具体的场景描述
        "整洁": "物品整齐摆放，台面干净",
        "凌乱": "物品散落，略显无序",
        "温馨": "光线柔和，氛围舒适"
    }

    for vague, specific in replacements.items():
        if vague in prompt and specific not in prompt:
            prompt = prompt.replace(vague, specific)

    return prompt


def add_technical_details(prompt):
    """
    添加技术细节（帧率、色调等）

    Args:
        prompt: 原始提示词

    Returns:
        str: 添加了技术细节的提示词
    """
    # Seedance 2.0 通常不需要帧率等技术参数
    # 但可以添加色调建议
    if "色调" not in prompt and "色温" not in prompt:
        # 根据场景添加色调
        if "早晨" in prompt or "清晨" in prompt:
            prompt = f"{prompt}，色温偏暖"
        elif "夜晚" in prompt or "晚上" in prompt:
            prompt = f"{prompt}，色温偏冷"

    return prompt


def validate_seedance_prompt(prompt):
    """
    验证提示词是否符合 Seedance 2.0 要求

    Args:
        prompt: 提示词

    Returns:
        dict: 验证结果
    """
    issues = []

    # 检查长度（Seedance 2.0 建议单个提示词不超过 200 字）
    if len(prompt) > 200:
        issues.append(f"提示词过长 ({len(prompt)} 字)，建议精简到 200 字以内")

    # 检查必需元素
    for element in REQUIRED_ELEMENTS:
        if not re.search(element, prompt):
            issues.append(f"缺少必需元素: {element}")

    # 检查是否有模糊词汇
    vague_terms = ["真实感", "氛围感", "高级感", "质感"]
    found_vague = [term for term in vague_terms if term in prompt]
    if found_vague:
        issues.append(f"包含模糊词汇: {', '.join(found_vague)}，建议具体化")

    return {
        "passed": len(issues) == 0,
        "issues": issues
    }


if __name__ == "__main__":
    # 测试
    test_prompt = """镜头1：英国女生微微皱眉，眼神在梳妆台面上扫视寻找东西，手在空中比划"找不到"的动作，略微前倾，整体情绪：困扰、无奈、着急。卧室梳妆台上化妆刷等一些物品散落凌乱，柔和窗光从左侧照入，手持镜头从50cm快速推进至30cm，轻微抖动，9:16竖屏，真实TikTok日常感。"""

    print("原始提示词:")
    print(test_prompt)
    print("\n" + "="*60 + "\n")

    optimized = optimize_single_prompt(test_prompt, "Black Makeup Bag")
    print("优化后提示词:")
    print(optimized)
    print("\n" + "="*60 + "\n")

    validation = validate_seedance_prompt(optimized)
    print("验证结果:")
    print(f"通过: {validation['passed']}")
    if validation['issues']:
        print("问题:")
        for issue in validation['issues']:
            print(f"  - {issue}")
