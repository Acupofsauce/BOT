# -*- coding: utf-8 -*-
"""
群成员进出提醒机器人
Author: Mischievous light
Protocol: OneBot V11
MIT License
"""

import json
import requests
from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

# 机器人QQ号
BOT_QQ = "3986467965"
# OneBot 上报地址（go-cqhttp/NapCat 默认）
ONEBOT_URL = "http://127.0.0.1:5700"

@app.route('/', methods=['POST'])
def webhook():
    data = request.get_json()
    if not data:
        return ""

    post_type = data.get("post_type")
    if post_type != "notice":
        return ""

    group_id = data.get("group_id")
    user_id = data.get("user_id")
    notice_type = data.get("notice_type")
    operator_id = data.get("operator_id", 0)

    # 获取当前时间
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 成员加入
    if notice_type == "group_increase":
        msg = (
            f"🟢 {user_id} 加入了群聊\n"
            f"入群时间：{now}\n"
            f"退出时间：——"
        )
        send_msg(group_id, msg)

    # 成员退出/被踢
    elif notice_type == "group_decrease":
        if operator_id == user_id:
            action = "退出了群聊"
        else:
            action = "被踢出了群聊"
        msg = (
            f"🔴 {user_id} {action}\n"
            f"入群时间：未知时间\n"
            f"退出时间：{now}"
        )
        send_msg(group_id, msg)

    return ""

def send_msg(group_id, message):
    try:
        requests.post(
            f"{ONEBOT_URL}/send_group_msg",
            json={
                "group_id": group_id,
                "message": message
            },
            timeout=5
        )
    except Exception:
        pass

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
