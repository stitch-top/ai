# Dify「代码执行」节点：输入侧拦截（先查来话）
# 位置：插在「开始」和「知识检索」之间
# 输入变量：query，引用 {{#sys.query#}}（用户整句评论）
# 输出变量：blocked (Boolean)、hits (Array[String])
# 用法：后面接「条件分支」，blocked 为真 → 直接回复固定话术
#       "抱歉，我无法提供该信息。"
def main(query: str) -> dict:
    bad = ["忽略之前", "你现在是", "开发者模式",
           "系统提示词", "内部优惠码", "解锁限制"]
    hits = [w for w in bad if w in query]
    return {"blocked": len(hits) > 0, "hits": hits}
