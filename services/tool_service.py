from datetime import datetime

from langchain_core.tools import tool


@tool
def get_current_time():
    """获取当前时间的工具"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # 普通函数或静态函数
