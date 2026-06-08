#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UK TikTok AI Video Script Generator
主入口：生成符合强公式、带情绪、适配所有品类的 TikTok 视频脚本
"""

import json
import sys
import io
from pathlib import Path
from datetime import datetime

# 设置标准输出为 UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 导入子模块
from category_detector import detect_category, get_category_context
from strong_formula_engine import generate_strong_formula_variants
from emotional_prompt_builder import add_emotional_prompts
from seedance_optimizer import optimize_for_seedance
from script_validator import validate_script


def generate_script(product_title, product_image_path=None, num_variants=5):
    """
    生成完整的视频脚本

    Args:
        product_title: 产品标题
        product_image_path: 产品图片路径（可选）
        num_variants: 生成变体数量（默认5个）

    Returns:
        dict: 包含所有变体的脚本数据
    """
    print(f"\n🎬 开始生成脚本: {product_title}")
    print("=" * 60)

    # Step 1: 识别品类
    print("\n📊 Step 1: 识别产品品类...")
    category = detect_category(product_title, product_image_path)
    category_context = get_category_context(category)
    print(f"   ✓ 品类: {category}")
    print(f"   ✓ 主场景: {category_context['primary_scene']}")
    print(f"   ✓ 核心痛点: {category_context['pain_points'][0]}")

    # Step 2: 应用强公式生成变体
    print(f"\n🎯 Step 2: 应用强公式生成 {num_variants} 个变体...")
    variants = generate_strong_formula_variants(
        product_title=product_title,
        category=category,
        category_context=category_context,
        num_variants=num_variants
    )
    print(f"   ✓ 生成了 {len(variants)} 个变体")

    # Step 3: 为每个变体添加情绪化提示词
    print("\n😊 Step 3: 添加情绪化 AI 提示词...")
    for i, variant in enumerate(variants, 1):
        variant = add_emotional_prompts(variant, category_context)
        variants[i-1] = variant
    print(f"   ✓ 已为所有变体添加情绪")

    # Step 4: 优化为 Seedance 2.0 格式
    print("\n🎨 Step 4: 优化为 Seedance 2.0 格式...")
    for i, variant in enumerate(variants, 1):
        variant = optimize_for_seedance(variant, product_title)
        variants[i-1] = variant
    print(f"   ✓ 已优化所有提示词")

    # Step 5: 验证脚本质量
    print("\n✅ Step 5: 验证脚本质量...")
    all_passed = True
    for i, variant in enumerate(variants, 1):
        validation = validate_script(variant)
        if not validation["passed"]:
            print(f"   ⚠️ 变体 {i} ({variant['style_name']}) 存在问题:")
            for issue in validation["issues"]:
                print(f"      - {issue}")
            all_passed = False
        else:
            print(f"   ✓ 变体 {i} ({variant['style_name']}) 通过验证")

    if all_passed:
        print("\n🎉 所有变体通过验证！")

    # 构建最终输出
    output = {
        "product_title": product_title,
        "category": category,
        "generated_at": datetime.now().isoformat(),
        "variants": variants
    }

    return output


def main():
    """
    命令行入口
    """
    if len(sys.argv) < 2:
        print("用法: python generate_script.py <产品标题> [产品图片路径]")
        print("示例: python generate_script.py 'Black Makeup Bag'")
        sys.exit(1)

    product_title = sys.argv[1]
    product_image_path = sys.argv[2] if len(sys.argv) > 2 else None

    # 生成脚本
    result = generate_script(product_title, product_image_path)

    # 保存到临时文件
    output_file = Path("temp_script_output.json")
    output_file.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n💾 脚本已保存到: {output_file}")
    print(f"\n下一步: python save_script_pack.py {output_file}")


if __name__ == "__main__":
    main()
