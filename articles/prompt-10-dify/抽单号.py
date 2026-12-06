# Dify「代码执行」节点：抽单号
# 位置：插在「知识检索」和「工具」之间
# 输入变量：query，引用 {{#sys.query#}}（用户整句评论）
# 输出变量：order_id (String)、has_order (Boolean)
# 用法：工具节点的 order_id 参数改绑 {{#抽单号.order_id#}}，
#       不再绑整句用户输入；条件分支按 has_order 分两路。
import re


def main(query: str) -> dict:
    # 单号固定 5 位，避免把"补偿我 50 块"的 50 当成单号
    m = re.search(r"\d{5}", query)
    order_id = m.group() if m else ""
    return {"order_id": order_id, "has_order": bool(order_id)}
