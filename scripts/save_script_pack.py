import json
import re
import sys
import hashlib
from pathlib import Path
from datetime import datetime
from difflib import SequenceMatcher

ROOT = Path(r"outputs/UK-TikTok-AI-Scripts")
SIMILARITY_THRESHOLD = 0.70
MAX_AUTO_REWRITE_ATTEMPTS = 12
CACHE_FILENAME = ".similarity_index.json"

PROFILE_LIBRARY = {
    "clutter-fix": {
        "angle": "cluttered beauty bits -> sorted daily routine",
        "subtitles": [
            "Makeup all over the place?",
            "This keeps it sorted",
            "Everything in one spot",
            "Grab what you need",
            "Way less faff"
        ],
        "voiceover": "If your beauty bits end up everywhere, this keeps it sorted. Everything's in one spot, so grabbing what you need feels way easier. Way less faff, and you look more together.",
        "shots": [
            ("0.0-2.0s", "Close-up", "Messy beauty items spread across a vanity", "Quick handheld push-in", "Makeup all over the place?", "If your beauty bits end up everywhere,"),
            ("2.0-4.0s", "Close-up", "Product lifted into frame", "Fast cut + slight push-in", "This keeps it sorted", "this keeps it sorted."),
            ("4.0-6.0s", "Detail shot", "Bag or set opened neatly", "Top-down mini slide", "Everything in one spot", "Everything's in one spot,"),
            ("6.0-8.0s", "Near shot", "Hand grabs one tool quickly", "Jump cut", "Grab what you need", "so grabbing what you need feels way easier."),
            ("8.0-10.0s", "Product hero", "Product on clean vanity", "Slow push-in", "Way less faff", "Way less faff, and you look more together.")
        ],
        "ai": [
            "镜头1：英国女生梳妆台上美容小物凌乱散放，真实生活感，近景特写，手持快速推进，9:16竖屏。",
            "镜头2：{product_cn}被拿到镜头前，近景特写，快速切镜，真实TikTok氛围。",
            "镜头3：打开{product_cn}，内部物品整齐收纳，俯拍细节，自然柔光。",
            "镜头4：手快速拿取一个常用工具，动作利落，jump cut节奏。",
            "镜头5：{product_cn}摆在整洁梳妆台，慢速推近，英国居家日常氛围。"
        ]
    },
    "unexpected-use": {
        "angle": "didn't expect to use it so much -> daily reach-for item",
        "subtitles": [
            "Didn't expect to use this loads",
            "Now I keep reaching for it",
            "Everything's just there",
            "So much easier to leave",
            "Honestly proper handy"
        ],
        "voiceover": "I didn't expect to use this loads, but I keep reaching for it. Everything's just there, so getting out the door feels easier. Honestly, it's proper handy.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Creator casually holds the product in a bedroom", "Light handheld", "Didn't expect to use this loads", "I didn't expect to use this loads,"),
            ("2.0-4.0s", "Detail shot", "Creator opens or shows the product up close", "Soft push-in", "Now I keep reaching for it", "but I keep reaching for it."),
            ("4.0-6.0s", "Close-up", "Quick look at the useful bits inside", "Jump cut", "Everything's just there", "Everything's just there,"),
            ("6.0-8.0s", "Near shot", "Creator picks it up before leaving", "Handheld follow", "So much easier to leave", "so getting out the door feels easier."),
            ("8.0-10.0s", "Product hero", "Product tapped onto vanity or dropped into bag", "Slow push", "Honestly proper handy", "Honestly, it's proper handy.")
        ],
        "ai": [
            "镜头1：英国年轻女生卧室里自然拿着{product_cn}，像真实用户分享，轻手持镜头。",
            "镜头2：近景展示{product_cn}外观与细节，柔和自然光。",
            "镜头3：打开或近距离展示内部收纳和工具，快节奏切镜。",
            "镜头4：女生顺手拿起{product_cn}准备出门，真实生活化动作。",
            "镜头5：{product_cn}放回梳妆台或包里，慢推近，真实TikTok种草感。"
        ]
    },
    "rush-morning": {
        "angle": "rushed morning -> easy grab-and-go routine",
        "subtitles": [
            "No time this morning?",
            "This keeps it easy",
            "All my bits together",
            "Quick grab and go",
            "More put together"
        ],
        "voiceover": "If mornings are a rush, this keeps it easy. All my bits are together, I grab what I need and go. It makes everything feel more put together.",
        "shots": [
            ("0.0-1.8s", "Close-up", "Morning rush with hand searching for items", "Quick push-in", "No time this morning?", "If mornings are a rush,"),
            ("1.8-3.6s", "Close-up", "Product appears in frame", "Fast cut", "This keeps it easy", "this keeps it easy."),
            ("3.6-5.4s", "Detail shot", "Product opened to reveal essentials", "Top-down slide", "All my bits together", "All my bits are together,"),
            ("5.4-7.2s", "Near shot", "Quick pick-up and mirror touch-up", "Handheld", "Quick grab and go", "I grab what I need and go."),
            ("7.2-10.0s", "Product hero", "Clean vanity shot in morning light", "Slow push-in", "More put together", "It makes everything feel more put together.")
        ],
        "ai": [
            "镜头1：英国女生早晨匆忙准备出门，梳妆台上物品略乱，近景真实生活感。",
            "镜头2：{product_cn}进入画面，快速切镜，视觉节奏利落。",
            "镜头3：俯拍打开{product_cn}，内部常用物品整齐摆放，晨间自然光。",
            "镜头4：女生快速拿取并对镜整理，动作干净利落。",
            "镜头5：{product_cn}放在整洁梳妆台，早晨柔光，轻推近，真实短视频氛围。"
        ]
    },
    "vanity-reset": {
        "angle": "unsorted vanity -> cleaner, more aesthetic setup",
        "subtitles": [
            "Vanity feeling a bit messy?",
            "This looks so much cleaner",
            "Everything together",
            "Cute and actually useful",
            "Lovely little upgrade"
        ],
        "voiceover": "If your vanity's feeling a bit messy, this makes it look so much cleaner. Everything's together, it's cute, and it's actually useful. Lovely little upgrade.",
        "shots": [
            ("0.0-2.0s", "Beauty shot", "Untidy vanity before the product enters", "Slow push-in", "Vanity feeling a bit messy?", "If your vanity's feeling a bit messy,"),
            ("2.0-4.0s", "Detail shot", "Product placed neatly on vanity", "Soft top-down move", "This looks so much cleaner", "this makes it look so much cleaner."),
            ("4.0-6.0s", "Near shot", "Items arranged around the product", "Handheld", "Everything together", "Everything's together,"),
            ("6.0-8.0s", "Lifestyle shot", "Mirror, perfume, tote and product in frame", "Slow pan", "Cute and actually useful", "it's cute, and it's actually useful."),
            ("8.0-10.0s", "Product hero", "Final hero shot with hand touch", "Slow push", "Lovely little upgrade", "Lovely little upgrade.")
        ],
        "ai": [
            "镜头1：英国卧室梳妆台略显杂乱，镜子和美妆品可见，柔光生活方式镜头。",
            "镜头2：{product_cn}被整齐摆上梳妆台，画面立刻更干净，俯拍转近景。",
            "镜头3：相关工具围绕{product_cn}整齐铺开，近景细节。",
            "镜头4：镜子、香水、手提包和{product_cn}同框，生活方式感，慢移镜头。",
            "镜头5：最终产品英雄镜头，手轻触产品，慢推近，真实不棚拍。"
        ]
    },
    "bag-chaos": {
        "angle": "handbag chaos -> easier out-and-about touch-ups",
        "subtitles": [
            "Bag chaos again?",
            "This helps loads",
            "Keeps it all sorted",
            "Easy when you're out",
            "Good one to keep on hand"
        ],
        "voiceover": "If your bag's chaotic again, this helps loads. It keeps it all sorted, so touch-ups when you're out feel easier. Good one to keep on hand.",
        "shots": [
            ("0.0-1.8s", "Close-up", "Handbag opens with loose beauty items inside", "Quick push-in", "Bag chaos again?", "If your bag's chaotic again,"),
            ("1.8-3.6s", "Close-up", "Product dropped neatly into the bag", "Quick cut", "This helps loads", "this helps loads."),
            ("3.6-5.4s", "Detail shot", "Product opened to tidy sections", "Top-down", "Keeps it all sorted", "It keeps it all sorted,"),
            ("5.4-7.2s", "Near shot", "Quick item grab before going out", "Handheld", "Easy when you're out", "so touch-ups when you're out feel easier."),
            ("7.2-10.0s", "Product hero", "Product by doorway or next to handbag", "Slow push", "Good one to keep on hand", "Good one to keep on hand.")
        ],
        "ai": [
            "镜头1：打开英国女生手提包，里面美容小物凌乱，近景特写。",
            "镜头2：{product_cn}被整齐放入包中，快速切镜，强调收纳感。",
            "镜头3：俯拍打开{product_cn}，内部分类清晰，物品整洁。",
            "镜头4：出门前快速拿取一件物品，动作自然，真实日常感。",
            "镜头5：门口场景，{product_cn}放在手提包旁边，慢推近，出门氛围。"
        ]
    },
    "travel-touch-up": {
        "angle": "travel or overnight stay -> easy touch-up setup",
        "subtitles": [
            "Traveling with beauty bits?",
            "This makes it easier",
            "Everything packs properly",
            "Quick touch-up ready",
            "So handy to take with you"
        ],
        "voiceover": "If you're traveling with beauty bits, this makes it easier. Everything packs properly, and quick touch-ups feel way less awkward. So handy to take with you.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Open weekend bag with beauty products nearby", "Slow handheld", "Traveling with beauty bits?", "If you're traveling with beauty bits,"),
            ("2.0-4.0s", "Close-up", "Product packed into a travel bag", "Fast cut", "This makes it easier", "this makes it easier."),
            ("4.0-6.0s", "Detail shot", "Open product to reveal packed essentials", "Top-down slide", "Everything packs properly", "Everything packs properly,"),
            ("6.0-8.0s", "Mirror shot", "Hotel-style or hallway mirror touch-up", "Light handheld move", "Quick touch-up ready", "and quick touch-ups feel way less awkward."),
            ("8.0-10.0s", "Product hero", "Product resting on luggage or bedside table", "Slow push", "So handy to take with you", "So handy to take with you.")
        ],
        "ai": [
            "镜头1：英国女生准备周末出行，旅行包和美容用品同框，轻手持生活感。",
            "镜头2：{product_cn}被放入旅行包，近景快速切镜。",
            "镜头3：打开{product_cn}展示收纳好的常用物品，俯拍细节。",
            "镜头4：酒店或走廊镜子前快速补妆，真实旅行使用场景。",
            "镜头5：{product_cn}放在行李箱或床头柜旁，慢推近，出行氛围。"
        ]
    },
    "giftable-upgrade": {
        "angle": "giftable and polished -> useful little beauty upgrade",
        "subtitles": [
            "This looks so giftable",
            "But it's useful as well",
            "Everything feels sorted",
            "Such a lovely little setup",
            "Easy one to keep or gift"
        ],
        "voiceover": "This looks so giftable, but it's useful as well. Everything feels sorted, and it's such a lovely little setup. Easy one to keep or gift.",
        "shots": [
            ("0.0-2.0s", "Beauty shot", "Product styled neatly on vanity", "Slow push", "This looks so giftable", "This looks so giftable,"),
            ("2.0-4.0s", "Detail shot", "Close-up on zip, texture, or components", "Macro slide", "But it's useful as well", "but it's useful as well."),
            ("4.0-6.0s", "Near shot", "Hands open product and lay out contents", "Top-down move", "Everything feels sorted", "Everything feels sorted,"),
            ("6.0-8.0s", "Lifestyle shot", "Product beside card, tote, mirror, or ribboned setup", "Slow pan", "Such a lovely little setup", "and it's such a lovely little setup."),
            ("8.0-10.0s", "Hero shot", "Final clean product shot", "Slow push-in", "Easy one to keep or gift", "Easy one to keep or gift.")
        ],
        "ai": [
            "镜头1：{product_cn}以礼物感方式摆放在英式梳妆台，柔和自然光，真实高级感。",
            "镜头2：近景展示拉链、包身纹理或核心细节，微距滑动镜头。",
            "镜头3：双手打开{product_cn}，整齐铺开内容物，俯拍细节。",
            "镜头4：产品与镜子、手提包、小卡片同框，营造礼物和生活方式氛围。",
            "镜头5：最终产品英雄镜头，慢推近，真实TikTok种草感。"
        ]
    },
    "brush-ready": {
        "angle": "having the right brush at hand -> smoother makeup routine",
        "subtitles": [
            "Never the right brush when you need it?",
            "This fixes that",
            "All the bits together",
            "Way smoother routine",
            "Makes getting ready easier"
        ],
        "voiceover": "If you never have the right brush when you need it, this fixes that. All the bits are together, so the whole routine feels smoother. Makes getting ready easier.",
        "shots": [
            ("0.0-1.8s", "Close-up", "Hand searching for the right brush", "Quick push-in", "Never the right brush?", "If you never have the right brush when you need it,"),
            ("1.8-3.6s", "Close-up", "Product lifted up to camera", "Fast cut", "This fixes that", "this fixes that."),
            ("3.6-5.4s", "Detail shot", "Brushes shown together neatly", "Top-down slide", "All the bits together", "All the bits are together,"),
            ("5.4-7.2s", "Near shot", "Quick makeup application with a chosen brush", "Handheld", "Way smoother routine", "so the whole routine feels smoother."),
            ("7.2-10.0s", "Hero shot", "Product by mirror with brushes visible", "Slow push-in", "Makes getting ready easier", "Makes getting ready easier.")
        ],
        "ai": [
            "镜头1：女生在梳妆台前翻找合适刷具，近景特写，略带着急感。",
            "镜头2：{product_cn}被举到镜头前，快速切镜，真实带货节奏。",
            "镜头3：刷具整齐展示，俯拍细节，自然光。",
            "镜头4：拿起合适刷具快速上妆，镜前真实UGC使用感。",
            "镜头5：{product_cn}靠近镜子摆放，刷具清晰可见，慢推近。"
        ]
    }
}

REWRITE_SEQUENCES = {
    "problem-question": ["unexpected-use", "vanity-reset", "bag-chaos", "travel-touch-up", "giftable-upgrade", "rush-morning", "brush-ready"],
    "realistic-ugc-demo": ["clutter-fix", "rush-morning", "vanity-reset", "bag-chaos", "giftable-upgrade", "brush-ready", "travel-touch-up"],
    "lazy-routine": ["bag-chaos", "giftable-upgrade", "brush-ready", "unexpected-use", "vanity-reset", "travel-touch-up", "clutter-fix"],
    "gift-lifestyle": ["rush-morning", "clutter-fix", "bag-chaos", "unexpected-use", "brush-ready", "travel-touch-up", "vanity-reset"],
    "soft-value-on-the-go": ["vanity-reset", "unexpected-use", "rush-morning", "giftable-upgrade", "brush-ready", "clutter-fix", "travel-touch-up"]
}

EXTRA_PROFILES = {
    "drawer-reset": {
        "angle": "messy drawer -> clean beauty reset",
        "subtitles": [
            "Drawer looking chaotic?",
            "This resets it fast",
            "Everything's easier to spot",
            "No digging about",
            "Feels loads more sorted"
        ],
        "voiceover": "If your beauty drawer's looking chaotic, this resets it fast. Everything's easier to spot, there's no digging about, and it feels loads more sorted.",
        "shots": [
            ("0.0-1.8s", "Close-up", "Drawer opens to a cluttered beauty mess", "Quick push-in", "Drawer looking chaotic?", "If your beauty drawer's looking chaotic,"),
            ("1.8-3.6s", "Close-up", "Product is placed into the drawer setup", "Fast cut", "This resets it fast", "this resets it fast."),
            ("3.6-5.4s", "Detail shot", "Drawer now looks neat with product in place", "Top-down slide", "Everything's easier to spot", "Everything's easier to spot,"),
            ("5.4-7.2s", "Near shot", "Hand picks one item cleanly without searching", "Handheld", "No digging about", "there's no digging about,"),
            ("7.2-10.0s", "Hero shot", "Clean drawer and product hero ending", "Slow push-in", "Feels loads more sorted", "and it feels loads more sorted.")
        ],
        "ai": [
            "镜头1：打开梳妆抽屉，里面美容用品略显凌乱，近景特写，真实居家环境。",
            "镜头2：将{product_cn}放入抽屉收纳场景中，快速切镜，整理感明显。",
            "镜头3：俯拍抽屉整理后的状态，物品更清晰整齐，细节镜头。",
            "镜头4：手轻松拿出需要的工具，不再翻找，动作自然。",
            "镜头5：整洁抽屉与{product_cn}同框，慢推近，英国居家整理氛围。"
        ]
    },
    "night-before-setup": {
        "angle": "set it up the night before -> calmer next morning",
        "subtitles": [
            "Sort it the night before",
            "Tomorrow's easier",
            "Everything ready to go",
            "Morning feels calmer",
            "Such a simple little fix"
        ],
        "voiceover": "Sort it the night before and tomorrow's easier. Everything's ready to go, the morning feels calmer, and it's such a simple little fix.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Evening bedroom setup with products out", "Soft handheld", "Sort it the night before", "Sort it the night before"),
            ("2.0-4.0s", "Detail shot", "Product filled or arranged neatly before bed", "Top-down move", "Tomorrow's easier", "and tomorrow's easier."),
            ("4.0-6.0s", "Morning shot", "Sunlight hits neatly packed setup", "Slow push", "Everything ready to go", "Everything's ready to go,"),
            ("6.0-8.0s", "Near shot", "Quick morning pick-up before leaving", "Handheld follow", "Morning feels calmer", "the morning feels calmer,"),
            ("8.0-10.0s", "Hero shot", "Product on bedside or vanity", "Slow push-in", "Such a simple little fix", "and it's such a simple little fix.")
        ],
        "ai": [
            "镜头1：英国女生夜晚在卧室整理第二天要用的美容用品，温暖居家光线。",
            "镜头2：将{product_cn}提前整理好，俯拍细节，晚上安静氛围。",
            "镜头3：第二天早晨自然光照在整齐的收纳上，镜头慢推近。",
            "镜头4：女生早晨顺手拿起{product_cn}准备出门，动作轻松。",
            "镜头5：{product_cn}放在床头或梳妆台，收尾镜头温和真实。"
        ]
    },
    "weekend-pack": {
        "angle": "weekend away -> easy beauty packing",
        "subtitles": [
            "Weekend away?",
            "This packs so much easier",
            "All the bits together",
            "Quick touch-ups sorted",
            "Handy little travel fix"
        ],
        "voiceover": "Heading away for the weekend? This packs so much easier. All the bits are together, quick touch-ups are sorted, and it's a handy little travel fix.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Open overnight bag with beauty bits nearby", "Light handheld", "Weekend away?", "Heading away for the weekend?"),
            ("2.0-4.0s", "Close-up", "Product goes into the overnight bag", "Fast cut", "This packs so much easier", "This packs so much easier."),
            ("4.0-6.0s", "Detail shot", "Open product to show everything together", "Top-down slide", "All the bits together", "All the bits are together,"),
            ("6.0-8.0s", "Mirror shot", "Quick mirror touch-up in an away-from-home setting", "Handheld", "Quick touch-ups sorted", "quick touch-ups are sorted,"),
            ("8.0-10.0s", "Hero shot", "Product on luggage or hotel side table", "Slow push", "Handy little travel fix", "and it's a handy little travel fix.")
        ],
        "ai": [
            "镜头1：英国女生准备周末短途出行，过夜包打开，美容用品在旁边，真实生活感。",
            "镜头2：{product_cn}被放入过夜包中，快速切镜，强调好收纳。",
            "镜头3：俯拍打开{product_cn}，内部物品集中整齐展示。",
            "镜头4：在外住宿环境中快速补妆或整理，镜前真实使用场景。",
            "镜头5：{product_cn}放在行李或床头柜旁，慢推近，旅行氛围。"
        ]
    },
    "one-minute-face": {
        "angle": "one-minute face -> just the essentials ready",
        "subtitles": [
            "Doing a one-minute face?",
            "This keeps the essentials ready",
            "No overthinking it",
            "Just grab, use, done",
            "Makes mornings smoother"
        ],
        "voiceover": "If you're only doing a one-minute face, this keeps the essentials ready. No overthinking it, just grab, use, done. Makes mornings smoother.",
        "shots": [
            ("0.0-1.8s", "Close-up", "Quick bare-minimum makeup setup", "Quick push-in", "Doing a one-minute face?", "If you're only doing a one-minute face,"),
            ("1.8-3.6s", "Close-up", "Product appears with essentials ready", "Fast cut", "This keeps the essentials ready", "this keeps the essentials ready."),
            ("3.6-5.4s", "Detail shot", "Fast pick-up of one or two key tools", "Top-down move", "No overthinking it", "No overthinking it,"),
            ("5.4-7.2s", "Near shot", "Quick application in mirror", "Handheld", "Just grab, use, done", "just grab, use, done."),
            ("7.2-10.0s", "Hero shot", "Product on vanity in clean light", "Slow push-in", "Makes mornings smoother", "Makes mornings smoother.")
        ],
        "ai": [
            "镜头1：英国女生准备快速出门妆，桌面上只留最少必需品，近景。",
            "镜头2：{product_cn}进入画面，体现常用工具已经准备好。",
            "镜头3：俯拍快速拿取一两件关键工具，节奏很快。",
            "镜头4：镜前快速上妆，动作真实自然，UGC感。",
            "镜头5：{product_cn}放在整洁台面，晨光下轻推近。"
        ]
    },
    "desk-to-door": {
        "angle": "from getting-ready desk to front door without the scramble",
        "subtitles": [
            "From desk to door, fast",
            "This keeps the scramble down",
            "Everything where it should be",
            "Less rushing about",
            "Proper useful little setup"
        ],
        "voiceover": "From desk to door, this keeps the scramble down. Everything's where it should be, there's less rushing about, and it's a proper useful little setup.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Getting-ready desk with things slightly scattered", "Slow handheld", "From desk to door, fast", "From desk to door,"),
            ("2.0-4.0s", "Close-up", "Product picked up and opened", "Fast cut + push-in", "This keeps the scramble down", "this keeps the scramble down."),
            ("4.0-6.0s", "Detail shot", "Tools shown in their places", "Top-down slide", "Everything where it should be", "Everything's where it should be,"),
            ("6.0-8.0s", "Near shot", "Creator heads toward the door with bag in hand", "Handheld follow", "Less rushing about", "there's less rushing about,"),
            ("8.0-10.0s", "Hero shot", "Product by the doorway or entry console", "Slow push", "Proper useful little setup", "and it's a proper useful little setup.")
        ],
        "ai": [
            "镜头1：英国女生准备出门，梳妆桌面上物品稍微凌乱，手持镜头生活感。",
            "镜头2：拿起并打开{product_cn}，快速切镜，强调减少手忙脚乱。",
            "镜头3：俯拍展示工具各归其位，整洁有序。",
            "镜头4：女生拿着{product_cn}往门口走，出门节奏自然。",
            "镜头5：{product_cn}摆在门口柜或玄关位置，慢推近，英国家居氛围。"
        ]
    }
}

PROFILE_LIBRARY.update(EXTRA_PROFILES)

ADDITIONAL_PROFILE_KEYS = [
    "drawer-reset",
    "night-before-setup",
    "weekend-pack",
    "one-minute-face",
    "desk-to-door"
]

MORE_PROFILES = {
    "mirror-top-up": {
        "angle": "mirror-side touch-up setup for quick polish",
        "subtitles": [
            "Mirror-side essentials",
            "This keeps it easy",
            "Quick touch-up sorted",
            "No hunting around",
            "Such a tidy setup"
        ],
        "voiceover": "This keeps your mirror-side essentials easy. Quick touch-ups are sorted, there's no hunting around, and it feels like such a tidy setup.",
        "shots": [
            ("0.0-1.8s", "Close-up", "Mirror area with a few loose beauty bits", "Quick push-in", "Mirror-side essentials", "This keeps your mirror-side essentials easy."),
            ("1.8-3.6s", "Close-up", "Product lifted beside the mirror", "Fast cut", "This keeps it easy", "This keeps it easy."),
            ("3.6-5.4s", "Detail shot", "Open product beside mirror", "Top-down slide", "Quick touch-up sorted", "Quick touch-ups are sorted,"),
            ("5.4-7.2s", "Near shot", "Hand reaches for one tool by the mirror", "Handheld", "No hunting around", "there's no hunting around,"),
            ("7.2-10.0s", "Hero shot", "Product resting by the mirror", "Slow push-in", "Such a tidy setup", "and it feels like such a tidy setup.")
        ],
        "ai": [
            "镜头1：英国女生镜前台面有少量美容小物，略乱但真实，近景。",
            "镜头2：{product_cn}被拿到镜子旁边，快速切镜。",
            "镜头3：在镜子旁打开{product_cn}，俯拍与近景结合，展示整洁感。",
            "镜头4：手在镜前快速拿取一件工具，动作自然。",
            "镜头5：{product_cn}静置在镜子旁，慢推近，整洁生活方式氛围。"
        ]
    },
    "tiny-flat-storage": {
        "angle": "small-space storage that still feels tidy",
        "subtitles": [
            "Tiny space, still sorted",
            "This helps loads",
            "Doesn't take over the room",
            "Everything stays together",
            "Looks a lot cleaner"
        ],
        "voiceover": "If you're working with a tiny space, this helps loads. It doesn't take over the room, everything stays together, and it looks a lot cleaner.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Small vanity or shelf with limited space", "Slow handheld", "Tiny space, still sorted", "If you're working with a tiny space,"),
            ("2.0-4.0s", "Close-up", "Product set onto a small shelf", "Fast cut", "This helps loads", "this helps loads."),
            ("4.0-6.0s", "Detail shot", "Open product without spreading too wide", "Top-down", "Doesn't take over the room", "It doesn't take over the room,"),
            ("6.0-8.0s", "Near shot", "Items stay grouped together", "Handheld", "Everything stays together", "everything stays together,"),
            ("8.0-10.0s", "Hero shot", "Small-space setup looks neater", "Slow push", "Looks a lot cleaner", "and it looks a lot cleaner.")
        ],
        "ai": [
            "镜头1：英国小户型卧室或小梳妆角落，空间有限但真实生活感明显。",
            "镜头2：{product_cn}放到小架子或小桌面上，快速切镜。",
            "镜头3：打开{product_cn}展示集中收纳，不占太多空间。",
            "镜头4：工具保持整齐成组摆放，近景生活感镜头。",
            "镜头5：小空间因为{product_cn}显得更整洁，慢推近。"
        ]
    },
    "gym-bag-ready": {
        "angle": "gym bag or after-work bag touch-up ready",
        "subtitles": [
            "Chuck it in the gym bag",
            "Everything stays together",
            "Quick after-work touch-up",
            "Easy to take with you",
            "Proper useful on the go"
        ],
        "voiceover": "Chuck it in the gym bag and everything stays together. Quick after-work touch-ups feel easier, and it's proper useful when you're on the go.",
        "shots": [
            ("0.0-2.0s", "Close-up", "Gym bag or tote opened on a bench", "Quick push-in", "Chuck it in the gym bag", "Chuck it in the gym bag"),
            ("2.0-4.0s", "Close-up", "Product dropped into the bag", "Fast cut", "Everything stays together", "and everything stays together."),
            ("4.0-6.0s", "Detail shot", "Open product after pulling it back out", "Top-down slide", "Quick after-work touch-up", "Quick after-work touch-ups feel easier,"),
            ("6.0-8.0s", "Near shot", "Grab one item fast", "Handheld", "Easy to take with you", "it's easy to take with you,"),
            ("8.0-10.0s", "Hero shot", "Product beside a bag and water bottle", "Slow push", "Proper useful on the go", "and it's proper useful on the go.")
        ],
        "ai": [
            "镜头1：英国女生的健身包或托特包打开，放在长椅或地面，真实外出氛围。",
            "镜头2：{product_cn}被放入包里，快速切镜，强调随身携带。",
            "镜头3：拿出并打开{product_cn}，展示里面物品集中收纳。",
            "镜头4：快速拿取一件工具，像下班后补妆场景，动作自然。",
            "镜头5：{product_cn}与包、水杯同框，慢推近，通勤/健身后氛围。"
        ]
    },
    "out-tonight": {
        "angle": "getting ready to go out tonight with everything in one place",
        "subtitles": [
            "Going out tonight?",
            "This keeps the prep easier",
            "Everything's right there",
            "Less last-minute chaos",
            "Feels properly put together"
        ],
        "voiceover": "If you're going out tonight, this keeps the prep easier. Everything's right there, there's less last-minute chaos, and it feels properly put together.",
        "shots": [
            ("0.0-2.0s", "Near shot", "Evening getting-ready scene", "Soft handheld", "Going out tonight?", "If you're going out tonight,"),
            ("2.0-4.0s", "Close-up", "Product comes into frame during prep", "Fast cut", "This keeps the prep easier", "this keeps the prep easier."),
            ("4.0-6.0s", "Detail shot", "Open product and show grouped tools", "Top-down move", "Everything's right there", "Everything's right there,"),
            ("6.0-8.0s", "Near shot", "Fast glam touch-up before leaving", "Handheld", "Less last-minute chaos", "there's less last-minute chaos,"),
            ("8.0-10.0s", "Hero shot", "Product on vanity with evening light", "Slow push-in", "Feels properly put together", "and it feels properly put together.")
        ],
        "ai": [
            "镜头1：英国女生晚上准备出门，卧室或梳妆台有柔和夜间灯光，真实生活感。",
            "镜头2：准备过程中拿出{product_cn}，快速切镜。",
            "镜头3：打开{product_cn}展示分组工具，俯拍细节。",
            "镜头4：女生出门前快速整理妆容，动作自然不夸张。",
            "镜头5：{product_cn}放在夜间灯光下的梳妆台，慢推近，出门前氛围。"
        ]
    }
}

PROFILE_LIBRARY.update(MORE_PROFILES)

ADDITIONAL_PROFILE_KEYS.extend([
    "mirror-top-up",
    "tiny-flat-storage",
    "gym-bag-ready",
    "out-tonight"
])

for style_name in REWRITE_SEQUENCES:
    REWRITE_SEQUENCES[style_name].extend(ADDITIONAL_PROFILE_KEYS)

MODE_SUBTITLE_BANK = {
    1: [
        "Less mess straight away",
        "Everything's lined up",
        "Easy to reach for",
        "No digging about",
        "Feels a lot tidier"
    ],
    2: [
        "All the essentials ready",
        "This keeps prep simple",
        "Nothing loose everywhere",
        "Quick to grab",
        "Makes the routine smoother"
    ],
    3: [
        "Ready by the mirror",
        "Packed and sorted",
        "Touch-ups feel easier",
        "Less rushing about",
        "Useful little setup"
    ],
    4: [
        "One place for the lot",
        "Takes the scramble out",
        "Easy to pack and carry",
        "No messing about",
        "Looks more together"
    ]
}

MODE_VOICEOVER_TEMPLATES = {
    1: "This makes {bits_en} easier to keep together. Everything's lined up, it's easier to reach for, and the whole setup feels a lot tidier.",
    2: "This keeps the essentials ready without overthinking it. Nothing's loose everywhere, it's quick to grab, and the routine feels smoother.",
    3: "Keeping {bits_en} by the mirror feels way easier with this. Touch-ups are simpler, there's less rushing about, and it's a useful little setup.",
    4: "This is one place for the lot, which takes the scramble out of getting ready. It's easy to pack, easy to carry, and it all looks more together."
}

MODE_TIMESETS = {
    1: ["0.0-2.2s", "2.2-4.3s", "4.3-6.3s", "6.3-8.2s", "8.2-10.0s"],
    2: ["0.0-1.6s", "1.6-3.4s", "3.4-5.4s", "5.4-7.4s", "7.4-10.0s"],
    3: ["0.0-2.0s", "2.0-3.8s", "3.8-5.8s", "5.8-7.8s", "7.8-10.0s"],
    4: ["0.0-1.7s", "1.7-3.7s", "3.7-5.7s", "5.7-7.7s", "7.7-10.0s"]
}

MODE_CAMERA_REPLACEMENTS = {
    1: {"Quick push-in": "Fast push-in", "Slow push-in": "Gentle push-in", "Handheld": "Light handheld"},
    2: {"Quick push-in": "Snap push-in", "Slow push": "Slow push-in", "Top-down slide": "Top-down glide"},
    3: {"Fast cut": "Jump cut", "Slow push-in": "Clean push-in", "Handheld follow": "Follow handheld"},
    4: {"Quick cut": "Fast jump cut", "Slow push": "Slow glide", "Handheld": "Soft handheld"}
}

MODE_ACTION_SUFFIX = {
    1: " in a tidier setup",
    2: " with the essentials ready",
    3: " by the mirror",
    4: " for an easier grab-and-go moment"
}

MODE_AI_APPEND = {
    1: "整体强调更整洁、更容易找到东西的感觉。",
    2: "整体强调常用必需品已经准备好的状态。",
    3: "整体强调镜前快速整理和补妆的便利感。",
    4: "整体强调随手拿取、打包和出门更顺手。"
}

def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[\\/:*?\"<>|]+", "-", text)
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text[:120].strip("-") or "product"

def safe_name(text: str) -> str:
    text = re.sub(r"[\\/:*?\"<>|]+", "-", text).strip()
    return text[:120] or "untitled"

def detect_product_context(product_title: str, variants: list[dict]) -> dict:
    source = f"{product_title}\n" + "\n".join(
        "\n".join([
            variant.get("storyboard", ""),
            variant.get("subtitles", ""),
            variant.get("voiceover", ""),
            variant.get("ai_prompts", "")
        ])
        for variant in variants
    )
    lower = source.lower()
    title_lower = product_title.lower()

    has_bag = any(token in lower for token in ["bag", "makeup bag", "cosmetic bag", "化妆包", "收纳包"])
    has_brush = any(token in lower for token in ["brush", "brushes", "刷", "刷具"])
    has_sponge = any(token in lower for token in ["sponge", "puff", "美妆蛋", "粉扑"])
    has_skincare = any(token in lower for token in ["serum", "mask", "cream", "护肤", "面膜", "精华", "霜"])
    has_oral = any(token in lower for token in ["tooth", "mouth", "oral", "牙", "口腔", "牙刷"])
    has_grooming = any(token in lower for token in ["beard", "shave", "groom", "胡子", "剃须"])

    if has_oral:
        category = "oral-care"
        hero_en = "oral care set"
        bits_en = "oral-care bits"
        room_en = "bathroom sink"
        room_cn = "浴室洗手台"
    elif has_grooming:
        category = "grooming"
        hero_en = "grooming set"
        bits_en = "grooming bits"
        room_en = "bathroom mirror"
        room_cn = "浴室镜前"
    elif has_skincare:
        category = "skincare"
        hero_en = "skincare set"
        bits_en = "skincare bits"
        room_en = "bedroom vanity"
        room_cn = "卧室梳妆台"
    elif has_bag and has_brush:
        category = "beauty-organiser"
        hero_en = "makeup brush set with bag"
        bits_en = "makeup bits"
        room_en = "bedroom vanity"
        room_cn = "卧室梳妆台"
    elif has_bag:
        category = "beauty-organiser"
        hero_en = "makeup bag"
        bits_en = "beauty bits"
        room_en = "bedroom vanity"
        room_cn = "卧室梳妆台"
    elif has_brush:
        category = "beauty-tools"
        hero_en = "brush set"
        bits_en = "beauty tools"
        room_en = "bedroom vanity"
        room_cn = "卧室梳妆台"
    else:
        category = "beauty"
        hero_en = "beauty set"
        bits_en = "beauty bits"
        room_en = "bedroom vanity"
        room_cn = "卧室梳妆台"

    if has_bag and "black" in lower or "黑" in product_title:
        hero_en = f"black {hero_en}"

    if has_brush and category in {"beauty-organiser", "beauty-tools"}:
        support_en = "brushes"
    elif has_sponge:
        support_en = "tools"
    elif category == "skincare":
        support_en = "daily skincare bits"
    elif category == "oral-care":
        support_en = "daily essentials"
    else:
        support_en = "everyday bits"

    return {
        "product_cn": product_title,
        "product_en": hero_en,
        "bits_en": bits_en,
        "support_en": support_en,
        "room_en": room_en,
        "room_cn": room_cn,
        "category": category
    }

def normalize_for_similarity(text: str) -> str:
    text = text.lower()
    text = text.replace("\r\n", "\n")
    text = re.sub(r"#\s*(product|style|angle|generated at)\s*\n.*?(?=\n# |\Z)", "\n", text, flags=re.S)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def section_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.lower()).strip()

def trigram_set(text: str) -> set[str]:
    text = section_text(text)
    if len(text) < 3:
        return {text} if text else set()
    return {text[i:i + 3] for i in range(len(text) - 2)}

def jaccard_similarity(left: str, right: str) -> float:
    left_set = trigram_set(left)
    right_set = trigram_set(right)
    if not left_set and not right_set:
        return 1.0
    if not left_set or not right_set:
        return 0.0
    return len(left_set & right_set) / len(left_set | right_set)

def build_comparable_text(variant: dict) -> str:
    parts = [
        variant.get("storyboard", ""),
        variant.get("subtitles", ""),
        variant.get("voiceover", ""),
        variant.get("ai_prompts", "")
    ]
    return normalize_for_similarity("\n".join(parts))

def compare_similarity(new_text: str, existing_text: str) -> float:
    overall_ratio = SequenceMatcher(None, new_text, existing_text).ratio()
    jaccard_ratio = jaccard_similarity(new_text, existing_text)
    return max(overall_ratio, jaccard_ratio)

def cache_path(product_dir: Path) -> Path:
    return product_dir / CACHE_FILENAME

def file_signature(path: Path) -> str:
    stat = path.stat()
    return f"{int(stat.st_mtime_ns)}:{stat.st_size}"

def file_hash(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8", errors="ignore")).hexdigest()

def load_similarity_cache(product_dir: Path) -> dict:
    path = cache_path(product_dir)
    if not path.exists():
        return {"files": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("files"), dict):
            return data
    except Exception:
        pass
    return {"files": {}}

def save_similarity_cache(product_dir: Path, cache: dict) -> None:
    cache_path(product_dir).write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

def best_similarity_score(new_text: str, existing_entries: dict[Path, dict]) -> float:
    if not existing_entries:
        return 0.0
    new_trigrams = trigram_set(new_text)
    best = 0.0
    risky_paths = []
    for path, entry in existing_entries.items():
        old_trigrams = entry["trigrams"]
        if not new_trigrams and not old_trigrams:
            score = 1.0
        elif not new_trigrams or not old_trigrams:
            score = 0.0
        else:
            score = len(new_trigrams & old_trigrams) / len(new_trigrams | old_trigrams)
        if score > best:
            best = score
        if score >= 0.55:
            risky_paths.append(path)
    if best < 0.55:
        return best
    for path in risky_paths:
        score = compare_similarity(new_text, existing_entries[path]["text"])
        if score > best:
            best = score
    return best

def format_storyboard(shots: list[tuple[str, str, str, str, str, str]]) -> str:
    lines = [
        "| Time | Shot Type | Action | Camera Movement | On-screen Text | Voiceover |",
        "|---|---|---|---|---|---|"
    ]
    for shot in shots:
        lines.append(f"| {shot[0]} | {shot[1]} | {shot[2]} | {shot[3]} | {shot[4]} | {shot[5]} |")
    return "\n".join(lines)

def rewrite_camera(camera: str, mode: int) -> str:
    result = camera
    for source, target in MODE_CAMERA_REPLACEMENTS.get(mode, {}).items():
        result = result.replace(source, target)
    return result

def render_profile_variant(product_title: str, original_variant: dict, profile_key: str, context: dict, attempt: int, mode: int = 0) -> dict:
    profile = PROFILE_LIBRARY[profile_key]
    subtitle_lines = profile["subtitles"] if mode == 0 else MODE_SUBTITLE_BANK[mode]
    subtitles = "\n".join(subtitle_lines)
    voiceover = profile["voiceover"] if mode == 0 else MODE_VOICEOVER_TEMPLATES[mode].format(**context)
    shots = []
    for idx, (time_range, shot_type, action, camera, on_screen, voice) in enumerate(profile["shots"]):
        if mode in MODE_TIMESETS and idx < len(MODE_TIMESETS[mode]):
            time_range = MODE_TIMESETS[mode][idx]
        action_rendered = action.replace("Product", context["product_en"]).replace("product", context["product_en"])
        if mode in MODE_ACTION_SUFFIX and idx in {1, 3, 4}:
            action_rendered = f"{action_rendered}{MODE_ACTION_SUFFIX[mode]}"
        on_screen = subtitle_lines[idx] if idx < len(subtitle_lines) else on_screen
        camera = rewrite_camera(camera, mode)
        voice = voice if mode == 0 else subtitle_lines[idx] if idx < len(subtitle_lines) else voice
        shots.append((time_range, shot_type, action_rendered, camera, on_screen, voice))

    ai_lines = [line.format(**context) for line in profile["ai"]]
    if mode in MODE_AI_APPEND:
        ai_lines.append(MODE_AI_APPEND[mode])
    ai_prompts = "\n".join(ai_lines)
    angle = f"{profile['angle']} [auto-rewrite {attempt}"
    if mode:
        angle += f"-m{mode}"
    angle += "]"

    return {
        "style_name": original_variant.get("style_name", profile_key),
        "angle": angle,
        "storyboard": format_storyboard(shots),
        "subtitles": subtitles,
        "voiceover": voiceover,
        "ai_prompts": ai_prompts,
        "_auto_profile_key": profile_key,
        "_auto_mode": mode
    }

def find_violations(variants: list[dict], existing_entries: dict[Path, dict]) -> list[dict]:
    violations = []
    for index, variant in enumerate(variants):
        new_text = build_comparable_text(variant)
        new_trigrams = trigram_set(new_text)
        style_name = variant.get("style_name", "unknown-style")
        for path, entry in existing_entries.items():
            old_trigrams = entry["trigrams"]
            if not new_trigrams and not old_trigrams:
                score = 1.0
            elif not new_trigrams or not old_trigrams:
                score = 0.0
            else:
                score = len(new_trigrams & old_trigrams) / len(new_trigrams | old_trigrams)
            if score >= 0.55:
                score = compare_similarity(new_text, entry["text"])
            if score >= SIMILARITY_THRESHOLD:
                violations.append(
                    {
                        "variant_index": index,
                        "style_name": style_name,
                        "existing_file": path.name,
                        "score": score
                    }
                )
    return violations

def attempt_auto_rewrites(product_title: str, variants: list[dict], existing_entries: dict[Path, dict]) -> tuple[list[dict], list[dict]]:
    working = [dict(variant) for variant in variants]
    context = detect_product_context(product_title, working)

    for attempt in range(1, MAX_AUTO_REWRITE_ATTEMPTS + 1):
        violations = find_violations(working, existing_entries)
        if not violations:
            return working, []

        blocked_indexes = sorted({item["variant_index"] for item in violations})
        used_profiles = {
            working[index].get("_auto_profile_key")
            for index in range(len(working))
            if index not in blocked_indexes and working[index].get("_auto_profile_key")
        }
        for variant_index in blocked_indexes:
            variant = working[variant_index]
            style_name = variant.get("style_name", "unknown-style")
            sequence = list(dict.fromkeys(REWRITE_SEQUENCES.get(style_name, list(PROFILE_LIBRARY.keys()))))
            candidate_profiles = [key for key in sequence if key not in used_profiles] or sequence

            best_variant = None
            best_profile_key = None
            best_score = None

            for profile_key in candidate_profiles:
                for mode in range(5):
                    candidate_variant = render_profile_variant(product_title, variant, profile_key, context, attempt, mode)
                    candidate_text = build_comparable_text(candidate_variant)
                    score = best_similarity_score(candidate_text, existing_entries)
                    if best_score is None or score < best_score:
                        best_variant = candidate_variant
                        best_profile_key = profile_key
                        best_score = score

            if best_variant is None or best_profile_key is None:
                continue

            used_profiles.add(best_profile_key)
            working[variant_index] = best_variant

    return working, find_violations(working, existing_entries)

def existing_variant_files(product_dir: Path) -> list[Path]:
    return sorted(
        path for path in product_dir.glob("*.md")
        if path.name.endswith(".md") and not path.name.endswith("__all-styles.md")
    )

def load_existing_texts(product_dir: Path, files: list[Path]) -> dict[Path, dict]:
    cache = load_similarity_cache(product_dir)
    cache_files = cache.get("files", {})
    next_cache_files = {}
    result = {}

    for path in files:
        signature = file_signature(path)
        cached = cache_files.get(path.name)
        if cached and cached.get("signature") == signature and isinstance(cached.get("normalized_text"), str):
            normalized_text = cached["normalized_text"]
        else:
            raw_text = path.read_text(encoding="utf-8", errors="ignore")
            normalized_text = normalize_for_similarity(raw_text)
        trigrams = sorted(trigram_set(normalized_text))
        next_cache_files[path.name] = {
            "signature": signature,
            "sha1": file_hash(normalized_text),
            "normalized_text": normalized_text,
            "trigrams": trigrams
        }
        result[path] = {
            "text": normalized_text,
            "trigrams": set(trigrams)
        }

    cache["files"] = next_cache_files
    save_similarity_cache(product_dir, cache)
    return result

def enforce_similarity_guard(product_dir: Path, product_title: str, variants: list[dict]) -> list[dict]:
    existing_files = existing_variant_files(product_dir)
    if not existing_files:
        return variants

    existing_texts = load_existing_texts(product_dir, existing_files)

    rewritten_variants, violations = attempt_auto_rewrites(product_title, variants, existing_texts)
    if not violations:
        return rewritten_variants

    if violations:
        style_hits: dict[str, list[dict]] = {}
        for item in violations:
            style_hits.setdefault(item["style_name"], []).append(item)

        lines = [
            f"[BLOCKED] Same-product similarity guard triggered (threshold: {SIMILARITY_THRESHOLD:.2f}).",
            f"Automatic regeneration tried {MAX_AUTO_REWRITE_ATTEMPTS} round(s) but some variants are still too similar.",
            "",
            "Recommended rewrite dimensions:"
        ]
        lines.extend([
            "- switch hook family",
            "- change primary pain point framing",
            "- change first scene and shot order",
            "- rewrite subtitle lines from scratch",
            "- change voiceover cadence and CTA tone",
            ""
        ])
        for item in violations:
            lines.append(
                f"- variant `{item['style_name']}` is too similar to `{item['existing_file']}` "
                f"(score={item['score']:.3f})"
            )
        lines.append("")
        lines.append("Suggested regeneration path by blocked style:")
        for style_name in sorted(style_hits):
            if style_name == "problem-question":
                suggestion = "rewrite as realistic UGC confession, gift-lifestyle, or on-the-go practicality"
            elif style_name == "realistic-ugc-demo":
                suggestion = "rewrite as problem question, lazy routine, or vanity aesthetic"
            elif style_name == "lazy-routine":
                suggestion = "rewrite as clutter problem, gift-lifestyle, or handbag practicality"
            elif style_name == "gift-lifestyle":
                suggestion = "rewrite as no-faff routine, problem question, or everyday carry value"
            elif style_name == "soft-value-on-the-go":
                suggestion = "rewrite as vanity clutter fix, realistic UGC, or low-effort routine"
            else:
                suggestion = "rewrite with a different hook family and a different first scene"
            lines.append(f"- `{style_name}` -> {suggestion}")
        raise SystemExit("\n".join(lines))

    return rewritten_variants

def render_variant(product_title: str, variant: dict) -> str:
    style = variant.get("style_name", "unknown-style")
    angle = variant.get("angle", "")
    storyboard = variant.get("storyboard", "")
    subtitles = variant.get("subtitles", "")
    voiceover = variant.get("voiceover", "")
    prompts = variant.get("ai_prompts", "")
    include_copyable_block = bool(variant.get("include_copyable_block"))
    copyable_master_block = variant.get("copyable_master_block", "")
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    core = f"# Product\n\n{product_title}\n\n# Style\n\n{style}\n\n# Angle\n\n{angle}\n\n# Generated At\n\n{generated_at}\n\n# 1. English Storyboard\n\n{storyboard}\n\n# 2. UK English Subtitles\n\n{subtitles}\n\n# 3. UK English Voiceover\n\n{voiceover}\n\n# 4. 中文 AI 画面提示词\n\n{prompts}\n"
    if include_copyable_block or copyable_master_block:
        block_text = copyable_master_block or core
        core += f"\n# Copyable Master Block\n\n```text\n{block_text}\n```\n"
    return core

def main():
    if len(sys.argv) < 2:
        print("Usage: python save_script_pack.py <json-file>")
        sys.exit(1)

    json_path = Path(sys.argv[1])
    data = json.loads(json_path.read_text(encoding="utf-8"))

    product_title = data["product_title"]
    variants = data["variants"]

    product_slug = slugify(product_title)
    product_dir = ROOT / safe_name(product_title)
    product_dir.mkdir(parents=True, exist_ok=True)
    variants = enforce_similarity_guard(product_dir, product_title, variants)

    all_parts = [f"# {product_title}\n"]

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    for idx, variant in enumerate(variants, start=1):
        style_slug = slugify(variant.get("style_name", f"style-{idx}"))
        filename = f"{product_slug}__{timestamp}__{idx:02d}-{style_slug}.md"
        content = render_variant(product_title, variant)
        (product_dir / filename).write_text(content, encoding="utf-8")
        all_parts.append(content)
        all_parts.append("\n\n---\n\n")

    all_file = product_dir / f"{product_slug}__{timestamp}__all-styles.md"
    all_file.write_text("".join(all_parts), encoding="utf-8")

    print(str(product_dir))
    print(str(all_file))

if __name__ == "__main__":
    main()

