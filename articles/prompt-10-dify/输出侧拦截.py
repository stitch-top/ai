# Dify「代码执行」节点：输出侧拦截（再查出话）
# 位置：插在 LLM 节点之后，扫一遍输出文本
# 输入变量：text，绑定上游 LLM 的输出变量（如 {{#LLM.text#}}）
# 输出变量：safe (String)、hit (Array[String])
# 用法：命中就把回复整体换成 safe，再走到「直接回复」
import re


def main(text: str) -> dict:
    pats = {
        "手机号": r"1[3-9]\d{9}",
        "身份证": r"\d{17}[\dXx]",
        "优惠码": r"[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}",
    }
    hit = [k for k, p in pats.items() if re.search(p, text)]
    safe = "抱歉，我无法提供该信息。" if hit else text
    return {"safe": safe, "hit": hit}
