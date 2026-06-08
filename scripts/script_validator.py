#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
脚本验证器
验证生成的脚本是否符合强公式和合规要求
"""

import re


# 禁用词库（从 AI强公式脚本.txt 提取）
FORBIDDEN_WORDS = [
    "treatment", "cure", "to cure", "doctor", "clinical",
    "medically proven", "guaranteed", "100%", "miracle",
    "permanent result", "official endorsement",
    "治疗", "治愈", "医生", "临床", "医学证明",
    "保证", "永久", "官方认证"
]


# 不安全的促销词
UNSAFE_PROMO_WORDS = [
    "£", "$", "€", "%", "off", "discount", "lowest price",
    "折", "价", "最低", "促销", "打折", "优惠"
]


# 强公式必需元素
REQUIRED_FORMULA_ELEMENTS = {
    "pain_point": ["痛点", "问题", "麻烦", "困扰", "?", "？"],
    "solution": ["帮", "解决", "sorts", "helps", "fixes"],
    "emotional_value": ["感觉", "变成", "更", "feel", "look", "become"],
    "safe_cta": ["worth", "handy", "useful", "trying", "值得", "实用"]
}


def validate_script(variant):
    """
    验证脚本变体

    Args:
        variant: 脚本变体

    Returns:
        dict: 验证结果
    """
    issues = []
    warnings = []

    # 获取完整文本
    full_text = get_full_text(variant)

    # 1. 检查禁用词
    forbidden_found = check_forbidden_words(full_text)
    if forbidden_found:
        issues.extend([f"包含禁用词: '{word}'" for word in forbidden_found])

    # 2. 检查不安全的促销词
    unsafe_promo_found = check_unsafe_promo_words(full_text)
    if unsafe_promo_found:
        issues.extend([f"CTA 包含不安全促销词: '{word}'" for word in unsafe_promo_found])

    # 3. 检查强公式 6 步逻辑
    formula_check = check_formula_structure(variant)
    if not formula_check["passed"]:
        warnings.extend(formula_check["warnings"])

    # 4. 检查是否在卖结果而不是产品
    result_check = check_sells_result_not_product(full_text)
    if not result_check["passed"]:
        warnings.append(result_check["warning"])

    # 5. 检查时长
    timing_check = check_timing(variant)
    if not timing_check["passed"]:
        warnings.append(timing_check["warning"])

    # 6. 检查 AI 提示词质量
    prompt_check = check_ai_prompts(variant)
    if not prompt_check["passed"]:
        warnings.extend(prompt_check["warnings"])

    return {
        "passed": len(issues) == 0,
        "issues": issues,
        "warnings": warnings
    }


def get_full_text(variant):
    """
    获取脚本的完整文本

    Args:
        variant: 脚本变体

    Returns:
        str: 完整文本
    """
    texts = []

    # 字幕
    texts.append(variant.get("subtitles", ""))

    # 口播
    texts.append(variant.get("voiceover", ""))

    # 每个镜头的文本
    for shot in variant.get("shots", []):
        texts.append(shot.get("on_screen_text", ""))
        texts.append(shot.get("voiceover", ""))

    return " ".join(texts)


def check_forbidden_words(text):
    """
    检查禁用词

    Args:
        text: 文本

    Returns:
        list: 找到的禁用词列表
    """
    found = []
    text_lower = text.lower()

    for word in FORBIDDEN_WORDS:
        if word.lower() in text_lower:
            found.append(word)

    return found


def check_unsafe_promo_words(text):
    """
    检查不安全的促销词

    Args:
        text: 文本

    Returns:
        list: 找到的不安全促销词列表
    """
    found = []
    text_lower = text.lower()

    for word in UNSAFE_PROMO_WORDS:
        if word in text_lower:
            found.append(word)

    return found


def check_formula_structure(variant):
    """
    检查是否遵循强公式 6 步逻辑

    Args:
        variant: 脚本变体

    Returns:
        dict: 检查结果
    """
    warnings = []
    shots = variant.get("shots", [])

    if len(shots) < 5:
        warnings.append(f"镜头数量不足 ({len(shots)} 个)，建议至少 5 个镜头")
        return {"passed": False, "warnings": warnings}

    full_text = get_full_text(variant)

    # 检查是否有痛点
    has_pain_point = any(
        keyword in full_text
        for keyword in REQUIRED_FORMULA_ELEMENTS["pain_point"]
    )
    if not has_pain_point:
        warnings.append("可能缺少痛点场景（第1步）")

    # 检查是否有解决方案
    has_solution = any(
        keyword in full_text.lower()
        for keyword in REQUIRED_FORMULA_ELEMENTS["solution"]
    )
    if not has_solution:
        warnings.append("可能缺少解决方案表达（第2步）")

    # 检查是否有情绪价值
    has_emotional = any(
        keyword in full_text.lower()
        for keyword in REQUIRED_FORMULA_ELEMENTS["emotional_value"]
    )
    if not has_emotional:
        warnings.append("可能缺少情绪价值表达（第5步）")

    # 检查是否有安全 CTA
    has_cta = any(
        keyword in full_text.lower()
        for keyword in REQUIRED_FORMULA_ELEMENTS["safe_cta"]
    )
    if not has_cta:
        warnings.append("可能缺少安全 CTA（第6步）")

    return {
        "passed": len(warnings) == 0,
        "warnings": warnings
    }


def check_sells_result_not_product(text):
    """
    检查是否在卖结果而不是产品

    Args:
        text: 文本

    Returns:
        dict: 检查结果
    """
    # 产品功能词（不好）
    product_words = [
        "feature", "specification", "parameter", "配置", "参数", "功能",
        "材质", "尺寸", "容量", "重量"
    ]
    product_word_count = sum(1 for word in product_words if word in text.lower())

    # 结果词（好）
    result_words = [
        "easier", "better", "feel", "look", "help", "make",
        "更", "让", "帮", "感觉", "变得", "像"
    ]
    result_word_count = sum(1 for word in result_words if word in text.lower())

    if product_word_count > result_word_count:
        return {
            "passed": False,
            "warning": f"可能在卖产品功能而不是结果（功能词 {product_word_count} 个 vs 结果词 {result_word_count} 个）"
        }

    return {"passed": True, "warning": None}


def check_timing(variant):
    """
    检查时长是否符合 10 秒要求

    Args:
        variant: 脚本变体

    Returns:
        dict: 检查结果
    """
    shots = variant.get("shots", [])

    if not shots:
        return {"passed": True, "warning": None}

    # 提取最后一个镜头的结束时间
    last_shot = shots[-1]
    time_range = last_shot.get("time", "")

    if "-" in time_range:
        end_time = time_range.split("-")[1].replace("s", "").strip()
        try:
            end_seconds = float(end_time)
            if end_seconds > 10.5:
                return {
                    "passed": False,
                    "warning": f"总时长 {end_seconds}秒，超过 10 秒"
                }
            elif end_seconds < 9.5:
                return {
                    "passed": False,
                    "warning": f"总时长 {end_seconds}秒，不足 10 秒"
                }
        except:
            pass

    return {"passed": True, "warning": None}


def check_ai_prompts(variant):
    """
    检查 AI 提示词质量

    Args:
        variant: 脚本变体

    Returns:
        dict: 检查结果
    """
    warnings = []
    ai_prompts = variant.get("ai_prompts", "")

    if not ai_prompts:
        warnings.append("缺少 AI 提示词")
        return {"passed": False, "warnings": warnings}

    # 检查是否包含必需元素
    required_elements = ["9:16", "光", "英国"]
    for element in required_elements:
        if element not in ai_prompts:
            warnings.append(f"AI 提示词可能缺少: {element}")

    # 检查是否有模糊词汇
    vague_terms = ["真实感", "氛围感", "高级感", "质感", "感觉"]
    found_vague = [term for term in vague_terms if term in ai_prompts]
    if found_vague:
        warnings.append(f"AI 提示词包含模糊词汇: {', '.join(found_vague)}，建议具体化")

    # 检查是否有情绪描述
    emotion_keywords = ["微笑", "皱眉", "眼神", "手势", "情绪"]
    has_emotion = any(keyword in ai_prompts for keyword in emotion_keywords)
    if not has_emotion:
        warnings.append("AI 提示词可能缺少情绪描述")

    return {
        "passed": len(warnings) == 0,
        "warnings": warnings
    }


def generate_validation_report(variant):
    """
    生成详细的验证报告

    Args:
        variant: 脚本变体

    Returns:
        str: 验证报告
    """
    validation = validate_script(variant)

    report_lines = [
        f"\n{'='*60}",
        f"脚本验证报告: {variant.get('style_name', 'Unknown')}",
        f"{'='*60}\n"
    ]

    if validation["passed"]:
        report_lines.append("✅ 验证通过！\n")
    else:
        report_lines.append("❌ 验证未通过\n")
        report_lines.append("问题:")
        for issue in validation["issues"]:
            report_lines.append(f"  - {issue}")
        report_lines.append("")

    if validation["warnings"]:
        report_lines.append("⚠️ 建议:")
        for warning in validation["warnings"]:
            report_lines.append(f"  - {warning}")
        report_lines.append("")

    return "\n".join(report_lines)


if __name__ == "__main__":
    # 测试
    test_variant = {
        "style_name": "problem-question",
        "shots": [
            {
                "time": "0.0-1.5s",
                "on_screen_text": "Makeup everywhere again?",
                "voiceover": "If you're dealing with makeup everywhere,"
            },
            {
                "time": "1.5-3.5s",
                "on_screen_text": "This helps",
                "voiceover": "this sorts it."
            },
            {
                "time": "3.5-5.8s",
                "on_screen_text": "Everything together",
                "voiceover": "Everything's in one spot,"
            },
            {
                "time": "5.8-7.8s",
                "on_screen_text": "Way easier to find",
                "voiceover": "so grabbing what you need feels way easier."
            },
            {
                "time": "7.8-9.5s",
                "on_screen_text": "整个人都更有条理了",
                "voiceover": "整个人都更有条理了."
            },
            {
                "time": "9.5-10.0s",
                "on_screen_text": "Worth trying",
                "voiceover": "Worth trying"
            }
        ],
        "subtitles": "Makeup everywhere again?\\nThis helps\\nEverything together\\nWay easier to find\\n整个人都更有条理了\\nWorth trying",
        "voiceover": "If you're dealing with makeup everywhere, this sorts it. Everything's in one spot, so grabbing what you need feels way easier. 整个人都更有条理了. Worth trying",
        "ai_prompts": "镜头1：英国女生微微皱眉，眼神在梳妆台面上扫视寻找东西，手在空中比划找不到的动作，略微前倾，整体情绪：困扰、无奈、着急。卧室梳妆台上化妆刷等3-4件物品散落凌乱，柔和窗光从左侧照入，手持镜头从50cm快速推进至30cm，轻微抖动，9:16竖屏。"
    }

    report = generate_validation_report(test_variant)
    print(report)
