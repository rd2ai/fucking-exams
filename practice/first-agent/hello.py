"""第一次调用文本模型。"""
import argparse
from contextlib import nullcontext
import os
from getpass import getpass
from types import SimpleNamespace


class RequestFailed(Exception):
    """一次模型请求未成功。"""


def connect(offline=False):
    if offline:
        return nullcontext(), "离线练习"

    try:
        from openai import OpenAI
    except ImportError:
        raise SystemExit("没有安装 OpenAI SDK。请在项目目录按教程创建 .venv 并安装依赖。") from None

    provider = os.getenv("RD2AI_PROVIDER", "deepseek").strip().lower()
    if provider == "deepseek":
        base_url = "https://api.deepseek.com"
        default_model = "deepseek-flash"
    elif provider == "ark":
        base_url = "https://ark.cn-beijing.volces.com/api/v3"
        default_model = "doubao-seed-2-0-mini-260428"
    else:
        raise SystemExit("RD2AI_PROVIDER 请填 deepseek 或 ark。")

    # 密钥从终端隐藏输入读取，也可以由环境变量提供。
    api_key = os.getenv("RD2AI_API_KEY", "").strip()
    if not api_key:
        api_key = getpass("粘贴该平台的 API Key（输入不显示）：").strip()
    if not api_key:
        raise SystemExit("没有读到 API Key。")
    model = os.getenv("RD2AI_MODEL", "").strip() or default_model
    client = OpenAI(
        api_key=api_key, base_url=base_url, timeout=30.0, max_retries=0
    )
    return client, model


def ask(client, model, messages):
    if client is None:
        return replay(messages)

    from openai import APIConnectionError, APIStatusError

    # 两个示例模型都支持关闭深度思考。普通短对话先限制输出长度。
    try:
        return client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=256,
            extra_body={"thinking": {"type": "disabled"}},
        )
    except APIStatusError as error:
        raise RequestFailed(f"请求失败（HTTP {error.status_code}）。请查本篇的排错表。") from error
    except APIConnectionError as error:
        raise RequestFailed("没有收到服务端响应。请检查网络、Base URL，或稍后再试。") from error


def replay(messages):
    # 用固定样例演示真实的消息流，不发网络请求。
    question = messages[-1]["content"].strip("。？? ")
    if question in ("请只回答两个字：收到", "我喜欢打篮球，练习时长两年半"):
        reply = "收到"
    elif question in ("我练习多久了", "你练习多久了"):
        seen = any(
            m["role"] == "user" and m["content"].strip("。？? ") == "我喜欢打篮球，练习时长两年半"
            for m in messages[:-1]
        )
        reply = "两年半" if seen else "这段对话里还没提到练习时长。"
    else:
        reply = "离线练习只回放本篇的篮球对话。"
    choice = SimpleNamespace(message=SimpleNamespace(content=reply), finish_reason="stop")
    return SimpleNamespace(choices=[choice], usage=None)


def show_usage(response):
    if response.usage:
        usage = response.usage
        print(f"[用量] 输入 {usage.prompt_tokens}，输出 {usage.completion_tokens} token")


def offline_requested():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="用固定答复练习，不调用 API")
    return parser.parse_args().offline


def main(offline=False):
    connection, model = connect(offline)
    if offline:
        print("离线练习 · 固定答复")
    with connection as client:
        try:
            response = ask(client, model, [
                {"role": "system", "content": "请用中文简短回答。"},
                {"role": "user", "content": "请只回答两个字：收到"},
            ])
        except RequestFailed as error:
            print(error)
            return 1

        choice = response.choices[0]
        print(choice.message.content or "模型没有返回可显示的文本。")
        show_usage(response)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(offline_requested()))
