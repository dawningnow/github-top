import requests
import base64


def fetch_trending_page():
    """
    从GitHub获取趋势页面内容
    
    Returns:
        str: 页面HTML内容，如果请求失败返回None
    """
    try:
        response = requests.get("https://github.com/trending", headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            },
            timeout=10
        )
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"请求失败: {e}")
        return None


def fetch_github_readme(owner, repo):
    """
    获取指定 GitHub 仓库的 README 内容

    Args:
        owner (str): 仓库所有者的用户名
        repo (str): 仓库名称

    Returns:
        str: README 的内容，如果请求失败则返回 None
    """
    readme_url = f"https://api.github.com/repos/{owner}/{repo}/readme"
    
    try:
        response = requests.get(readme_url, headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            }, 
            timeout=10
        )
        response.raise_for_status()
        
        # 响应内容是 Base64 编码的 README 数据
        return base64.b64decode(response.json()['content']).decode('utf-8')
    except requests.RequestException as e:
        print(f"请求 README 失败: {e}")
        return None