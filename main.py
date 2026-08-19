from github_trending import crawler, mailer, parser


def fetch_and_send_trending_repositories():
    """
    获取GitHub趋势仓库并发送邮件
    
    Args:
        to_addresses (list): 收件人邮箱地址列表
    
    Returns:
        bool: 操作成功返回True，否则返回False
    """

    # 获取Trending页面内容
    html_content = crawler.fetch_trending_page()
    
    # 解析Trending html页面
    repositories = parser.parse_trending_repositories(html_content)
    
    # 发送邮件
    return mailer.send_email(repositories)


if __name__ == "__main__":
    fetch_and_send_trending_repositories()