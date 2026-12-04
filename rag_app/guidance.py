import re

EN_ABOUT = (
    "I help you find EU regulatory provisions relevant to warehouse AGVs and AMRs. "
    "For example, ask how long a technical file must be available, or enter a specific clause number."
)
ZH_ABOUT = "我可以帮你查找与仓库 AGV、AMR 相关的欧盟法规条款。比如，你可以查询技术文件需要保留多久，或直接输入条款编号。"

REPLIES = (
    (frozenset({"hello", "hi", "hey", "hello there", "hi there", "good morning", "good afternoon", "good evening"}),
     "Hello! What would you like to look up in the EU regulations?"),
    (frozenset({"introduce yourself", "who are you", "what are you", "what can you do", "what can you help me with",
                "help", "help me", "how do i use this", "how does this work", "what can i ask",
                "what can i ask you", "what is this tool"}),
     EN_ABOUT),
    (frozenset({"thanks", "thank you", "thanks a lot", "thank you very much", "many thanks"}),
     "You're welcome. Let me know if there's another provision you'd like to look up."),
    (frozenset({"你好", "您好", "嗨", "哈喽", "早上好", "下午好", "晚上好"}),
     "你好！你想查哪一项欧盟法规要求？"),
    (frozenset({"自我介绍", "介绍一下自己", "介绍下自己", "介绍自己", "介绍一下你自己", "你是谁", "你是什么", "你能做什么",
                "你可以做什么", "可以问什么", "我可以问什么", "怎么用", "怎么使用", "如何使用", "帮助"}),
     ZH_ABOUT),
    (frozenset({"谢谢", "谢谢你", "感谢", "多谢", "非常感谢"}),
     "不客气。有其他条款想核对的话，可以继续问我。"),
)


def basic_guidance(question: str) -> str | None:
    """Reply only when the whole input is a supported social or help request."""
    normalized = " ".join(question.casefold().split()).strip(" .!?。！？,，")
    request = re.sub(r"^(?:hello|hi|hey|你好|您好|嗨)[,.!，。！ ]+", "", normalized)
    request = re.sub(r"^(?:please\s+|请\s*)", "", request)
    request = request.removesuffix(" please").rstrip("。.!?")
    for phrases, response in REPLIES:
        if normalized in phrases or request in phrases:
            return response
    return None
