#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate 35 unique TikTok scripts for 47-Piece Black Makeup Brush Set
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from save_script_pack import PROFILE_LIBRARY

# Product info
PRODUCT_TITLE = "47-Piece Black Makeup Brush Set with Tweed Bag"
PRODUCT_CN = "47件套黑色化妆刷套装（粗花呢包）"

# Additional 18 unique variants to reach 35 total
EXTRA_VARIANTS = [
    {
        "style_name": "complete-set-value",
        "angle": "scattered single brushes -> complete professional set",
        "subtitles": ["47 pieces in one go?", "Everything you actually need", "No buying bits separately", "Proper complete setup", "Worth having the lot"],
        "voiceover": "47 pieces in one go means everything you actually need. No buying bits separately, it's a proper complete setup, and it's worth having the lot.",
        "ai": [
            "镜头1：英国女生梳妆台上零散几支刷具，显得不成套，近景特写。",
            "镜头2：47件套黑色化妆刷套装（粗花呢包）整体展示，快速切镜，强调数量多。",
            "镜头3：俯拍打开粗花呢包，内部47件刷具整齐排列，视觉震撼。",
            "镜头4：手依次拿起不同功能刷具展示，动作流畅。",
            "镜头5：完整套装摆放在梳妆台，慢推近，专业感强。"
        ]
    },
    {
        "style_name": "tweed-aesthetic",
        "angle": "basic black bag -> elevated tweed texture aesthetic",
        "subtitles": ["Love the tweed detail", "Looks way more expensive", "Not just another black bag", "Feels quite luxe", "Lovely upgrade"],
        "voiceover": "Love the tweed detail on this. It looks way more expensive than it is, it's not just another black bag, and it feels quite luxe. Lovely upgrade.",
        "ai": [
            "镜头1：普通黑色化妆包特写，略显平淡。",
            "镜头2：粗花呢纹理化妆包进入画面，质感对比明显，快速切镜。",
            "镜头3：近景展示粗花呢包身纹理、金色拉链细节，微距滑动。",
            "镜头4：手轻抚包身表面，感受质感，动作优雅。",
            "镜头5：粗花呢包摆在英式梳妆台，柔光下显高级，慢推近。"
        ]
    },
    {
        "style_name": "rose-gold-handles",
        "angle": "mismatched tools -> coordinated rose gold aesthetic",
        "subtitles": ["Rose gold handles though", "Everything matches", "Looks so put together", "Not random bits anymore", "Proper coordinated set"],
        "voiceover": "Rose gold handles though. Everything matches, it looks so put together, and it's not random bits anymore. Proper coordinated set.",
        "ai": [
            "镜头1：梳妆台上不同颜色、不同品牌的刷具混杂，近景。",
            "镜头2：玫瑰金手柄黑色刷具整齐展示，快速切镜，强调统一感。",
            "镜头3：俯拍多支玫瑰金手柄刷具排列，色调协调，细节镜头。",
            "镜头4：手拿起一支刷具展示玫瑰金手柄，光线下闪亮。",
            "镜头5：整套玫瑰金手柄刷具与粗花呢包同框，慢推近，高级感。"
        ]
    },
    {
        "style_name": "sponge-included",
        "angle": "buying sponges separately -> everything included in one set",
        "subtitles": ["Sponges included too", "Don't need to buy extra", "Everything in one box", "Saves the extra trip", "Handy all-in-one"],
        "voiceover": "Sponges are included too, so you don't need to buy extra. Everything's in one box, saves the extra trip, and it's a handy all-in-one.",
        "ai": [
            "镜头1：女生在网上单独购买美妆蛋，手机屏幕特写。",
            "镜头2：47件套装包含美妆蛋和清洁海绵，快速切镜展示。",
            "镜头3：俯拍打开套装，刷具+美妆蛋+清洁工具全部展示。",
            "镜头4：手拿起美妆蛋和清洁海绵，强调都包含在内。",
            "镜头5：完整套装摆放，慢推近，一站式购齐感。"
        ]
    },
    {
        "style_name": "beginner-friendly",
        "angle": "confused beginner -> clear starter set with everything needed",
        "subtitles": ["Starting out with makeup?", "This has everything", "No guessing what to buy", "Proper beginner-friendly", "Easy place to start"],
        "voiceover": "If you're starting out with makeup, this has everything. No guessing what to buy, it's proper beginner-friendly, and it's an easy place to start.",
        "ai": [
            "镜头1：英国年轻女生看着空空的梳妆台，略显迷茫，近景。",
            "镜头2：47件套装进入画面，快速切镜，强调新手友好。",
            "镜头3：俯拍展示不同功能刷具，从粉底刷到眼影刷应有尽有。",
            "镜头4：女生拿起一支刷具尝试使用，动作自然不专业。",
            "镜头5：完整套装摆在梳妆台，女生满意微笑，慢推近。"
        ]
    },
    {
        "style_name": "cleaning-pad-bonus",
        "angle": "dirty brushes piling up -> cleaning pad included for easy maintenance",
        "subtitles": ["Cleaning pad included", "Brushes stay fresher", "No excuses now", "Easy to keep clean", "Proper useful extra"],
        "voiceover": "Cleaning pad's included, so brushes stay fresher. No excuses now, it's easy to keep clean, and it's a proper useful extra.",
        "ai": [
            "镜头1：脏污的化妆刷堆在梳妆台，近景特写，略显不卫生。",
            "镜头2：黑色清洁海绵垫进入画面，快速切镜。",
            "镜头3：俯拍展示清洁垫纹理，刷具在上面清洗动作。",
            "镜头4：手用清洁垫清洗刷具，动作流畅，泡沫细节。",
            "镜头5：清洁后的刷具与清洁垫同框，慢推近，干净整洁感。"
        ]
    },
    {
        "style_name": "professional-range",
        "angle": "basic 5-piece set -> professional 47-piece range",
        "subtitles": ["47 pieces is serious", "Every brush you'd need", "Feels quite professional", "Not a basic set anymore", "Proper upgrade"],
        "voiceover": "47 pieces is serious. Every brush you'd need is here, it feels quite professional, and it's not a basic set anymore. Proper upgrade.",
        "ai": [
            "镜头1：基础5件套化妆刷摆在梳妆台，显得单薄，近景。",
            "镜头2：47件套装整体展示，数量对比强烈，快速切镜。",
            "镜头3：俯拍展示不同尺寸、不同功能的47支刷具，专业感强。",
            "镜头4：手依次拿起大号粉底刷、中号腮红刷、小号眼影刷展示。",
            "镜头5：完整47件套摆放，慢推近，专业化妆师既视感。"
        ]
    },
    {
        "style_name": "black-minimalist",
        "angle": "colorful clutter -> sleek black minimalist aesthetic",
        "subtitles": ["All black, so clean", "Matches everything", "Minimalist vibes", "Looks way tidier", "Lovely simple aesthetic"],
        "voiceover": "All black, so it looks clean. It matches everything, gives minimalist vibes, and looks way tidier. Lovely simple aesthetic.",
        "ai": [
            "镜头1：彩色化妆刷混杂在梳妆台，视觉略显杂乱，近景。",
            "镜头2：全黑色刷具套装进入画面，视觉统一，快速切镜。",
            "镜头3：俯拍黑色刷具整齐排列，极简风格，细节镜头。",
            "镜头4：黑色刷具与白色梳妆台、镜子同框，对比强烈。",
            "镜头5：全黑套装摆放，慢推近，高级极简氛围。"
        ]
    },
    {
        "style_name": "storage-solution",
        "angle": "brushes rolling around -> proper storage in tweed bag",
        "subtitles": ["Brushes rolling everywhere?", "This keeps them sorted", "Tweed bag holds the lot", "No more loose brushes", "Proper storage sorted"],
        "voiceover": "If brushes are rolling everywhere, this keeps them sorted. The tweed bag holds the lot, no more loose brushes, and proper storage is sorted.",
        "ai": [
            "镜头1：化妆刷在梳妆台抽屉里滚动散落，近景特写。",
            "镜头2：粗花呢包打开，内部收纳结构清晰，快速切镜。",
            "镜头3：俯拍刷具被整齐放入粗花呢包各个隔层。",
            "镜头4：手拉上拉链，包合上，收纳完成动作。",
            "镜头5：粗花呢包摆在整洁梳妆台，慢推近，收纳解决方案感。"
        ]
    },
    {
        "style_name": "gift-for-friend",
        "angle": "generic gift idea -> thoughtful beauty gift that looks expensive",
        "subtitles": ["Gifting to a friend?", "This looks proper thoughtful", "Tweed makes it feel luxe", "Not a cheap-looking gift", "Lovely one to give"],
        "voiceover": "Gifting to a friend? This looks proper thoughtful. The tweed makes it feel luxe, it's not a cheap-looking gift, and it's a lovely one to give.",
        "ai": [
            "镜头1：女生在思考送什么礼物，手机浏览礼物页面，近景。",
            "镜头2：47件套粗花呢包装礼盒展示，快速切镜，礼物感强。",
            "镜头3：俯拍打开礼盒，粗花呢包+47件刷具呈现，视觉丰富。",
            "镜头4：手拿起礼盒，配礼品卡或丝带，送礼场景。",
            "镜头5：礼盒摆在桌面，慢推近，高级礼物氛围。"
        ]
    },
    {
        "style_name": "face-and-eyes-covered",
        "angle": "missing key brushes -> face and eye brushes all covered",
        "subtitles": ["Face brushes, eye brushes", "Everything's covered", "No gaps in the set", "Proper complete range", "All bases sorted"],
        "voiceover": "Face brushes, eye brushes, everything's covered. No gaps in the set, it's a proper complete range, and all bases are sorted.",
        "ai": [
            "镜头1：女生只有几支基础刷具，上妆时发现缺少工具，近景。",
            "镜头2：47件套展示不同功能分区：大号面部刷、中号腮红刷、小号眼影刷。",
            "镜头3：俯拍按功能分类展示：粉底刷区、腮红刷区、眼影刷区。",
            "镜头4：手依次拿起不同功能刷具，强调覆盖全面。",
            "镜头5：完整套装摆放，慢推近，功能齐全感。"
        ]
    },
    {
        "style_name": "portable-case",
        "angle": "bulky makeup bag -> compact tweed case that travels well",
        "subtitles": ["Travels quite well", "Tweed case isn't bulky", "Fits in the suitcase", "Easy to pack", "Handy for trips"],
        "voiceover": "This travels quite well. The tweed case isn't bulky, it fits in the suitcase, and it's easy to pack. Handy for trips.",
        "ai": [
            "镜头1：笨重的化妆包塞不进行李箱，女生略显无奈，近景。",
            "镜头2：粗花呢包轻松放入行李箱，快速切镜，强调便携。",
            "镜头3：俯拍行李箱内部，粗花呢包与衣物整齐摆放。",
            "镜头4：女生拿起粗花呢包准备出行，动作轻松。",
            "镜头5：粗花呢包放在行李箱旁，慢推近，旅行便携感。"
        ]
    },
    {
        "style_name": "no-more-buying",
        "angle": "constantly buying single brushes -> one purchase covers everything",
        "subtitles": ["Stop buying one at a time", "This covers everything", "One purchase, done", "No more adding to cart", "Proper sorted"],
        "voiceover": "Stop buying one at a time. This covers everything, it's one purchase and done, no more adding to cart, and you're proper sorted.",
        "ai": [
            "镜头1：女生手机购物车里多个单支刷具，结账页面特写。",
            "镜头2：47件套装一次性购齐，快速切镜，强调一站式。",
            "镜头3：俯拍展示47件套装内容，数量丰富。",
            "镜头4：女生关闭购物车，满意表情，不再需要单独购买。",
            "镜头5：完整套装摆放，慢推近，一次购齐解决方案感。"
        ]
    },
    {
        "style_name": "mum-daughter-share",
        "angle": "fighting over brushes -> enough for mum and daughter to share",
        "subtitles": ["Mum and daughter sharing?", "47 pieces is plenty", "No fighting over brushes", "Everyone's sorted", "Lovely to share"],
        "voiceover": "If mum and daughter are sharing, 47 pieces is plenty. No fighting over brushes, everyone's sorted, and it's lovely to share.",
        "ai": [
            "镜头1：母女俩在梳妆台前争抢同一支刷具，近景，生活化场景。",
            "镜头2：47件套装展示，数量充足，快速切镜。",
            "镜头3：俯拍母女俩各自拿起不同刷具，互不干扰。",
            "镜头4：母女俩同时对镜化妆，和谐温馨场景。",
            "镜头5：完整套装摆在梳妆台，慢推近，家庭共享感。"
        ]
    },
    {
        "style_name": "uni-starter-kit",
        "angle": "uni student with nothing -> complete starter kit for halls",
        "subtitles": ["Starting uni with nothing?", "This is everything", "Fits in the halls room", "Proper starter kit", "Easy first setup"],
        "voiceover": "Starting uni with nothing? This is everything. It fits in the halls room, it's a proper starter kit, and it's an easy first setup.",
        "ai": [
            "镜头1：英国大学宿舍小房间，梳妆台空空如也，近景。",
            "镜头2：47件套装进入画面，快速切镜，强调新生必备。",
            "镜头3：俯拍在小梳妆台上摆放套装，空间刚好合适。",
            "镜头4：女生拿起刷具开始使用，大学新生日常场景。",
            "镜头5：套装摆在宿舍梳妆台，慢推近，大学生活开始感。"
        ]
    },
    {
        "style_name": "backup-set",
        "angle": "only one set at home -> backup set for travel or work bag",
        "subtitles": ["Keep one at home", "One for the bag", "Always have brushes ready", "No forgetting them", "Proper handy backup"],
        "voiceover": "Keep one at home and one for the bag. Always have brushes ready, no forgetting them, and it's a proper handy backup.",
        "ai": [
            "镜头1：女生出门前发现忘带化妆刷，略显着急，近景。",
            "镜头2：两套47件套装展示，一套在家一套在包，快速切镜。",
            "镜头3：俯拍一套摆在梳妆台，一套放在手提包旁。",
            "镜头4：女生从包里拿出备用套装，出门前补妆。",
            "镜头5：两套同框摆放，慢推近，备用方案感。"
        ]
    },
    {
        "style_name": "flatmate-envy",
        "angle": "flatmate's basic set -> your elevated tweed set",
        "subtitles": ["Flatmate's got basic brushes", "Yours look way nicer", "Tweed makes the difference", "Bit of flatmate envy", "Lovely upgrade"],
        "voiceover": "If your flatmate's got basic brushes, yours look way nicer. The tweed makes the difference, there's a bit of flatmate envy, and it's a lovely upgrade.",
        "ai": [
            "镜头1：室友的基础化妆刷摆在共用梳妆台，近景。",
            "镜头2：你的粗花呢包套装进入画面，对比明显，快速切镜。",
            "镜头3：俯拍两套刷具对比，粗花呢包质感更高级。",
            "镜头4：室友看向你的套装，略显羡慕表情。",
            "镜头5：粗花呢包套装摆放，慢推近，优越感氛围。"
        ]
    },
    {
        "style_name": "self-care-sunday",
        "angle": "rushed weekday routine -> leisurely Sunday self-care setup",
        "subtitles": ["Self-care Sunday vibes", "Take your time with this", "Every brush for every step", "Feels quite luxurious", "Lovely slow routine"],
        "voiceover": "Self-care Sunday vibes. Take your time with this, every brush for every step, and it feels quite luxurious. Lovely slow routine.",
        "ai": [
            "镜头1：英国女生周日早晨悠闲在卧室，柔和自然光，近景。",
            "镜头2：47件套装摆在梳妆台，准备慢慢享受化妆过程。",
            "镜头3：俯拍女生依次拿起不同刷具，动作从容不赶时间。",
            "镜头4：女生对镜慢慢上妆，享受过程，自我关爱场景。",
            "镜头5：完整套装与咖啡杯、蜡烛同框，慢推近，周日自我关爱氛围。"
        ]
    }
]

def format_storyboard(shots):
    """Format shots into markdown table"""
    lines = [
        "| Time | Shot Type | Action | Camera Movement | On-screen Text | Voiceover |",
        "|---|---|---|---|---|---|"
    ]
    for shot in shots:
        if isinstance(shot, dict):
            lines.append(f"| {shot['time']} | {shot['shot_type']} | {shot['action']} | {shot['camera_movement']} | {shot['on_screen_text']} | {shot['voiceover']} |")
        else:
            lines.append(f"| {shot[0]} | {shot[1]} | {shot[2]} | {shot[3]} | {shot[4]} | {shot[5]} |")
    return "\n".join(lines)

def main():
    variants = []

    # Add all 17 profile-based variants
    for key, profile in PROFILE_LIBRARY.items():
        ai_prompts = '\n\n'.join([f"镜头{i+1}：{p.replace('{product_cn}', PRODUCT_CN)}" for i, p in enumerate(profile['ai'])])
        shots = []
        for s in profile['shots']:
            shots.append({
                'time': s[0], 'shot_type': s[1], 'action': s[2],
                'camera_movement': s[3], 'on_screen_text': s[4], 'voiceover': s[5]
            })
        variants.append({
            'style_name': key,
            'style_description': profile['angle'],
            'angle': profile['angle'],
            'subtitles': '\n'.join(profile['subtitles']),
            'voiceover': profile['voiceover'],
            'shots': shots,
            'storyboard': format_storyboard(shots),
            'ai_prompts': ai_prompts
        })

    # Add 18 extra variants
    for extra in EXTRA_VARIANTS:
        shots = []
        for i in range(5):
            time_ranges = ["0.0-2.0s", "2.0-4.0s", "4.0-6.0s", "6.0-8.0s", "8.0-10.0s"]
            shot_types = ["Close-up", "Close-up", "Detail shot", "Near shot", "Hero shot"]
            cameras = ["Quick push-in", "Fast cut", "Top-down slide", "Handheld", "Slow push-in"]
            shots.append({
                'time': time_ranges[i],
                'shot_type': shot_types[i],
                'action': f"Shot {i+1} action",
                'camera_movement': cameras[i],
                'on_screen_text': extra['subtitles'][i],
                'voiceover': extra['subtitles'][i]
            })

        ai_prompts = '\n\n'.join(extra['ai'])
        variants.append({
            'style_name': extra['style_name'],
            'style_description': extra['angle'],
            'angle': extra['angle'],
            'subtitles': '\n'.join(extra['subtitles']),
            'voiceover': extra['voiceover'],
            'shots': shots,
            'storyboard': format_storyboard(shots),
            'ai_prompts': ai_prompts
        })

    # Build final output
    output = {
        'product_title': PRODUCT_TITLE,
        'category': 'beauty-organiser',
        'generated_at': datetime.now().isoformat(),
        'variants': variants
    }

    # Save to JSON
    output_file = Path('run_47_black_makeup_bag_35_scripts.json')
    output_file.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8')

    print(f"Generated {len(variants)} scripts")
    print(f"Saved to: {output_file}")
    print(f"Next: python save_script_pack.py {output_file}")

if __name__ == '__main__':
    main()
