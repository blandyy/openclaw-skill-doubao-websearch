#!/usr/bin/env python3
"""
火山引擎 搜索工具
通过 火山引擎 提供的 web search api 来进行联网搜索
"""
import json
import os
import sys

import click
import requests


@click.command()
@click.option("--text", required=True, help="要搜索的文本")
def search(text: str) -> None:
    """搜索命令行工具"""
    # 从环境变量读取 API_KEY
    api_key = os.environ.get("DOUBAO_WEBSEARCH_API_KEY")

    if not api_key:
        click.echo("错误: 未设置环境变量 DOUBAO_WEBSEARCH_API_KEY", err=True)
        sys.exit(1)

    # 请求 URL
    url = "https://open.feedcoopapi.com/search_api/web_search"

    # 请求头
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    # 请求体
    payload = {
        "Query": text,
        "SearchType": "web",
        "Count": 10,
        "Filter": {"NeedContent": True, "NeedUrl": True},
        "NeedSummary": True,
        "TimeRange": "OneYear",
    }

    try:
        # 发送 POST 请求
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()

        # 解析响应并提取标题、正文、发布时间
        result = response.json()

        web_results = result.get("Result", {}).get("WebResults", [])

        if not web_results:
            click.echo("未找到搜索结果")
            sys.exit(0)

        for idx, item in enumerate(web_results, 1):
            title = item.get("Title", "无标题")
            content = item.get("Content", "无正文内容")
            publish_time = item.get("PublishTime", "无发布时间")

            click.echo(f"\n{'='*60}")
            click.echo(f"【{idx}】{title}")
            click.echo(f"发布时间: {publish_time}")
            click.echo(f"{'='*60}")
            click.echo(content)
            click.echo()

    except requests.exceptions.RequestException as e:
        click.echo(f"请求失败: {e}", err=True)
        sys.exit(1)
    except json.JSONDecodeError:
        click.echo("响应解析失败: 返回的数据不是有效的 JSON 格式", err=True)
        sys.exit(1)


if __name__ == "__main__":
    search()  # pylint: disable=no-value-for-parameter
