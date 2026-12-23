"""用 PRAW 收集 r/AskReddit 高赞帖子，导出 CSV。

使用前：
1. 在 https://www.reddit.com/prefs/apps 创建一个 script 类型应用，拿到 client_id 和 client_secret。
2. 设置环境变量：REDDIT_CLIENT_ID、REDDIT_CLIENT_SECRET、REDDIT_USER_AGENT（任意唯一字符串）。
3. 安装依赖：pip install praw
4. 运行：python reddit_top_posts.py
"""
import csv
import os
from datetime import datetime, timezone, timedelta

import praw

START = datetime(2026, 10, 1, tzinfo=timezone.utc)
END = datetime(2026, 12, 24, tzinfo=timezone.utc)  # 不含 12-24，即截至 12-23
LIMIT = 200  # 先多抓一些，再按日期过滤、按点赞排序取前 100
TZ_CN = timezone(timedelta(hours=8))


def main() -> None:
    reddit = praw.Reddit(
        client_id=os.environ["REDDIT_CLIENT_ID"],
        client_secret=os.environ["REDDIT_CLIENT_SECRET"],
        user_agent=os.environ.get("REDDIT_USER_AGENT", "askreddit-collector by u/unknown"),
    )
    reddit.read_only = True

    rows = []
    for post in reddit.subreddit("AskReddit").top(time_filter="year", limit=LIMIT):
        created = datetime.fromtimestamp(post.created_utc, tz=timezone.utc)
        if not (START <= created < END):
            continue
        rows.append({
            "发布日期": created.astimezone(TZ_CN).strftime("%Y-%m-%d %H:%M"),
            "发布作者": str(post.author) if post.author else "[deleted]",
            "标题(英文)": post.title,
            "正文(英文)": post.selftext or "",
            "点赞数量": post.score,
            "回复数量": post.num_comments,
            "帖子链接": f"https://www.reddit.com{post.permalink}",
        })

    rows.sort(key=lambda r: r["点赞数量"], reverse=True)
    rows = rows[:100]

    with open("askreddit_top_posts.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else [])
        writer.writeheader()
        writer.writerows(rows)
    print(f"已导出 {len(rows)} 条到 askreddit_top_posts.csv")


if __name__ == "__main__":
    main()
