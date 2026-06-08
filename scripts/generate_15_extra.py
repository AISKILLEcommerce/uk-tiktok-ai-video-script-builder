#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import sys
import io
from pathlib import Path
from datetime import datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

PRODUCT_TITLE = "47-Piece Black Makeup Brush Set with Tweed Bag"
PRODUCT_CN = "47件套黑色化妆刷套装（粗花呢包）"

EXTRA_15 = [
    {
        "style_name": "birthday-treat",
        "angle": "boring birthday gift ideas -> standout beauty gift",
        "subtitles": ["Stuck on birthday gifts?", "This one always works", "47 pieces inside", "Looks way more than it costs", "They'll proper love it"],
        "voiceover": "Stuck on birthday gifts? This one always works. 47 pieces inside, it looks way more than it costs, and they'll proper love it.",
        "ai": [
            "镜头1：英国女生对着手机屏幕犯愁选礼物，表情纠结，近景特写。",
            "镜头2：47件套黑色化妆刷套装（粗花呢包）作为礼物出现在画面中，快速切镜。",
            "镜头3：俯拍打开粗花呢包，47件刷具整齐排列，像拆礼物的惊喜感。",
            "镜头4：手拿起套装展示粗花呢纹理和玫瑰金手柄，光线下质感好。",
            "镜头5：套装放在礼物袋旁边，慢推近，送礼仪式感。"
        ]
    },
    {
        "style_name": "content-creator-kit",
        "angle": "messy filming setup -> clean creator vanity with full brush set",
        "subtitles": ["Filming makeup content?", "This set sorts the background", "Everything matches on camera", "Looks proper put together", "Content just got easier"],
        "voiceover": "If you're filming makeup content, this set sorts the background. Everything matches on camera, it looks proper put together, and content just got easier.",
        "ai": [
            "镜头1：英国女生准备拍美妆视频，梳妆台背景杂乱不上镜，近景。",
            "镜头2：47件套黑色化妆刷套装（粗花呢包）摆上梳妆台，画面立刻整洁，快速切镜。",
            "镜头3：俯拍刷具整齐排列在粗花呢包旁，像美妆博主的布景，细节镜头。",
            "镜头4：手机镜头视角拍摄梳妆台，套装在画面中很上镜。",
            "镜头5：女生对着镜头微笑，套装作为背景，慢推近，创作者氛围。"
        ]
    },
    {
        "style_name": "christmas-sorted",
        "angle": "last-minute Christmas panic -> sorted gift with wow factor",
        "subtitles": ["Christmas shopping sorted", "One gift, 47 pieces", "Looks well impressive", "No more last-minute panic", "Proper crowd-pleaser"],
        "voiceover": "Christmas shopping sorted. One gift, 47 pieces, and it looks well impressive. No more last-minute panic, it's a proper crowd-pleaser.",
        "ai": [
            "镜头1：英国节日氛围，女生焦虑地看着购物清单，近景特写。",
            "镜头2：47件套黑色化妆刷套装（粗花呢包）出现在圣诞包装纸旁，快速切镜。",
            "镜头3：俯拍打开套装，47件刷具在节日灯光下展示，视觉丰富。",
            "镜头4：手将套装放入礼物盒，动作优雅，节日氛围。",
            "镜头5：包装好的套装放在圣诞树下，慢推近，节日送礼感。"
        ]
    },
    {
        "style_name": "post-declutter",
        "angle": "just decluttered old brushes -> fresh start with matching set",
        "subtitles": ["Just chucked the old ones", "Fresh start needed", "Everything new and matching", "Feels like a reset", "Proper satisfying"],
        "voiceover": "Just chucked the old ones, needed a fresh start. Everything's new and matching, it feels like a reset, and it's proper satisfying.",
        "ai": [
            "镜头1：英国女生把旧的破损化妆刷扔进垃圾桶，近景特写。",
            "镜头2：空空的梳妆台上，47件套黑色化妆刷套装（粗花呢包）进入画面，快速切镜。",
            "镜头3：俯拍打开全新套装，刷具崭新整齐，焕然一新的感觉。",
            "镜头4：手拿起新刷具触摸刷毛，感受柔软质感。",
            "镜头5：全新套装摆在整洁梳妆台，慢推近，重新开始的满足感。"
        ]
    },
    {
        "style_name": "moving-house",
        "angle": "packing chaos -> one bag holds all brushes for the move",
        "subtitles": ["Moving house soon?", "All brushes in one bag", "Nothing gets lost", "Unpacked in seconds", "One less thing to stress"],
        "voiceover": "Moving house soon? All brushes fit in one bag, nothing gets lost, unpacked in seconds, and it's one less thing to stress about.",
        "ai": [
            "镜头1：搬家纸箱堆叠，女生担心化妆工具散落丢失，近景。",
            "镜头2：47件套全部收进粗花呢包，拉链拉上，快速切镜。",
            "镜头3：粗花呢包放进搬家箱，体积小巧不占空间，俯拍。",
            "镜头4：新家梳妆台上打开粗花呢包，刷具完好无损。",
            "镜头5：新家整洁梳妆台，套装摆放好，慢推近，安顿感。"
        ]
    },
    {
        "style_name": "soft-bristle-feel",
        "angle": "scratchy cheap brushes -> soft premium bristles on skin",
        "subtitles": ["Soft bristles though", "No more scratchy brushes", "Feels lovely on skin", "Proper gentle application", "Skin says thank you"],
        "voiceover": "Soft bristles though. No more scratchy brushes, it feels lovely on skin, proper gentle application, and your skin says thank you.",
        "ai": [
            "镜头1：英国女生用旧刷具上妆，微微皱眉感觉刺痛，近景特写。",
            "镜头2：手拿起47件套中的粉底刷，刷毛柔软蓬松，快速切镜。",
            "镜头3：微距拍摄刷毛细节，柔软纤维在光线下闪烁。",
            "镜头4：刷具轻触脸颊，动作温柔，女生表情舒适放松。",
            "镜头5：多支柔软刷具排列展示，慢推近，触感高级。"
        ]
    },
    {
        "style_name": "gold-zip-detail",
        "angle": "plain boring case -> elegant gold zip tweed case",
        "subtitles": ["The gold zip detail", "Looks well posh", "Not your average case", "Feels a bit luxe", "Lovely little touch"],
        "voiceover": "The gold zip detail though. It looks well posh, not your average case, feels a bit luxe, and it's a lovely little touch.",
        "ai": [
            "镜头1：普通塑料化妆包特写，廉价感明显。",
            "镜头2：粗花呢包金色拉链特写，质感对比强烈，快速切镜。",
            "镜头3：微距拍摄金色双拉链头，手指轻拉拉链，金属光泽。",
            "镜头4：粗花呢纹理与金色拉链同框，俯拍细节。",
            "镜头5：整个粗花呢包在柔光下展示，慢推近，精致高级感。"
        ]
    },
    {
        "style_name": "eye-brush-range",
        "angle": "one eyeshadow brush for everything -> dedicated eye brushes for each step",
        "subtitles": ["Using one brush for eyes?", "This has proper eye brushes", "Blending brush, liner brush, all of it", "Eyes look way better", "Proper game changer"],
        "voiceover": "Using one brush for eyes? This has proper eye brushes. Blending brush, liner brush, all of it. Eyes look way better, it's a proper game changer.",
        "ai": [
            "镜头1：英国女生用一支刷具涂眼影，效果不均匀，近景特写。",
            "镜头2：47件套中的眼部刷具系列展示，多支不同功能，快速切镜。",
            "镜头3：俯拍排列晕染刷、眼线刷、眉刷、细节刷，功能标注。",
            "镜头4：手依次用不同眼部刷具上妆，效果精细。",
            "镜头5：完整眼部刷具系列与粗花呢包同框，慢推近，专业眼妆感。"
        ]
    },
    {
        "style_name": "tiktok-made-me",
        "angle": "scrolling TikTok -> TikTok made me buy it moment",
        "subtitles": ["TikTok made me get this", "47 pieces for real", "The tweed bag sold me", "Actually worth the hype", "No regrets at all"],
        "voiceover": "TikTok made me get this. 47 pieces for real, the tweed bag sold me, it's actually worth the hype, and no regrets at all.",
        "ai": [
            "镜头1：英国女生刷TikTok，看到推荐视频，眼睛一亮，近景。",
            "镜头2：快递到手，打开包裹露出47件套黑色化妆刷套装（粗花呢包），快速切镜。",
            "镜头3：俯拍开箱，47件刷具从包中取出排列，开箱惊喜感。",
            "镜头4：手拿起粗花呢包展示，表情满意，真实UGC感。",
            "镜头5：套装摆在梳妆台，女生对镜头竖大拇指，慢推近。"
        ]
    },
    {
        "style_name": "powder-blush-contour",
        "angle": "wrong brush for powder -> right brush for every face step",
        "subtitles": ["Right brush makes a difference", "Powder, blush, contour sorted", "Each one does its job", "Makeup sits way better", "Proper noticeable difference"],
        "voiceover": "Right brush makes a difference. Powder, blush, contour all sorted, each one does its job, makeup sits way better, and it's a proper noticeable difference.",
        "ai": [
            "镜头1：英国女生用不合适的刷具上粉底，粉感不均匀，近景。",
            "镜头2：47件套中的大号散粉刷、腮红刷、修容刷展示，快速切镜。",
            "镜头3：俯拍三支面部刷具排列，尺寸从大到小，功能清晰。",
            "镜头4：手用正确的刷具上妆，粉底服帖自然，效果对比。",
            "镜头5：面部刷具系列与粗花呢包同框，慢推近，专业底妆感。"
        ]
    },
    {
        "style_name": "date-night-ready",
        "angle": "scrambling before a date -> calm confident prep with full set",
        "subtitles": ["Date night prep sorted", "Everything right there", "No scrambling around", "Feeling proper confident", "Ready in minutes"],
        "voiceover": "Date night prep sorted. Everything's right there, no scrambling around, feeling proper confident, and ready in minutes.",
        "ai": [
            "镜头1：英国女生约会前慌张找化妆工具，表情焦急，近景。",
            "镜头2：打开47件套粗花呢包，所有工具一目了然，快速切镜。",
            "镜头3：俯拍刷具整齐排列，手快速选取需要的刷具。",
            "镜头4：女生从容上妆，动作自信优雅，镜前特写。",
            "镜头5：女生满意微笑看镜子，套装在旁边，慢推近，自信约会感。"
        ]
    },
    {
        "style_name": "replace-old-set",
        "angle": "worn-out old brush set -> brand new upgrade",
        "subtitles": ["Old set looking rough?", "Time for an upgrade", "47 fresh brushes", "Feels brand new again", "Should've done this sooner"],
        "voiceover": "Old set looking rough? Time for an upgrade. 47 fresh brushes, it feels brand new again, and honestly should've done this sooner.",
        "ai": [
            "镜头1：旧化妆刷掉毛、变形，近景特写，略显破旧。",
            "镜头2：全新47件套黑色化妆刷套装（粗花呢包）进入画面，新旧对比，快速切镜。",
            "镜头3：俯拍新刷具刷毛饱满整齐，与旧刷具对比明显。",
            "镜头4：手拿起新刷具感受刷毛弹性，表情满意。",
            "镜头5：全新套装替代旧刷具摆在梳妆台，慢推近，焕新感。"
        ]
    },
    {
        "style_name": "bridesmaid-prep",
        "angle": "group getting ready chaos -> organised bridesmaid prep",
        "subtitles": ["Bridesmaid prep sorted", "Everyone can use it", "47 pieces goes round", "No fighting over brushes", "Group ready, no stress"],
        "voiceover": "Bridesmaid prep sorted. Everyone can use it, 47 pieces goes round, no fighting over brushes, and the group's ready with no stress.",
        "ai": [
            "镜头1：几个英国女生挤在一起准备化妆，工具不够用，近景。",
            "镜头2：47件套黑色化妆刷套装（粗花呢包）打开，刷具充足，快速切镜。",
            "镜头3：俯拍多支刷具分给不同人使用，数量充裕。",
            "镜头4：女生们各自拿着刷具开心化妆，氛围轻松。",
            "镜头5：套装与伴娘礼服同框，慢推近，闺蜜准备氛围。"
        ]
    },
    {
        "style_name": "asmr-unboxing",
        "angle": "plain scroll-past content -> satisfying ASMR unboxing that stops the scroll",
        "subtitles": ["The sound of this zip", "So satisfying to open", "Look at all of these", "Every brush lined up", "Could watch this all day"],
        "voiceover": "The sound of this zip though. So satisfying to open, look at all of these, every brush lined up, and honestly could watch this all day.",
        "ai": [
            "镜头1：手指轻拉粗花呢包金色拉链，拉链声清脆，微距ASMR感。",
            "镜头2：包盖缓缓打开，露出整齐排列的刷具，快速切镜。",
            "镜头3：俯拍47支刷具一支支取出排列，动作缓慢有节奏感。",
            "镜头4：手指轻弹刷毛，柔软弹性，微距细节。",
            "镜头5：所有刷具整齐排列成扇形，慢推近，视觉满足感。"
        ]
    },
    {
        "style_name": "holiday-packing",
        "angle": "overpacked suitcase with loose brushes -> one compact bag for holiday",
        "subtitles": ["Holiday packing stress?", "All brushes in one bag", "Fits in the carry-on", "Nothing loose in the case", "Holiday ready, sorted"],
        "voiceover": "Holiday packing stress? All brushes fit in one bag, it fits in the carry-on, nothing loose in the case, and you're holiday ready, sorted.",
        "ai": [
            "镜头1：英国女生打包行李箱，化妆刷散落在衣服间，近景。",
            "镜头2：47件刷具全部收进粗花呢包，拉链拉上，体积紧凑，快速切镜。",
            "镜头3：粗花呢包放进随身行李，不占空间，俯拍。",
            "镜头4：到达目的地打开包，刷具完好整齐，度假氛围。",
            "镜头5：粗花呢包与护照、墨镜同框，慢推近，度假出行感。"
        ]
    }
]

def build_shots(subtitles):
    shot_types = ["Close-up", "Close-up", "Detail shot", "Near shot", "Hero shot"]
    cameras = ["Quick push-in", "Fast cut", "Top-down slide", "Handheld", "Slow push-in"]
    times = ["0.0-2.0s", "2.0-4.0s", "4.0-6.0s", "6.0-8.0s", "8.0-10.0s"]
    shots = []
    for i in range(5):
        shots.append({
            "time": times[i],
            "shot_type": shot_types[i],
            "action": f"Shot {i+1} action",
            "camera_movement": cameras[i],
            "on_screen_text": subtitles[i],
            "voiceover": subtitles[i]
        })
    return shots

def main():
    variants = []
    for v in EXTRA_15:
        ai_prompts = "\n\n".join(v["ai"])
        variants.append({
            "style_name": v["style_name"],
            "style_description": v["angle"],
            "angle": v["angle"],
            "subtitles": "\n".join(v["subtitles"]),
            "voiceover": v["voiceover"],
            "shots": build_shots(v["subtitles"]),
            "ai_prompts": ai_prompts
        })

    output = {
        "product_title": PRODUCT_TITLE,
        "category": "beauty-organiser",
        "generated_at": datetime.now().isoformat(),
        "variants": variants
    }

    output_file = Path("run_47_black_makeup_bag_15_extra.json")
    output_file.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated {len(variants)} scripts")
    print(f"Saved to: {output_file}")

if __name__ == "__main__":
    main()
