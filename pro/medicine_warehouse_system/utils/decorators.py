"""
装饰器模块
提供各种装饰器功能
"""
from functools import wraps
from flask import redirect, url_for, session


def login_required(f):
    """
    登录验证装饰器
    用于保护需要登录才能访问的路由
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            print("[登录验证] 用户未登录，重定向到登录页面")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """
    管理员权限验证装饰器
    用于保护需要管理员权限才能访问的路由
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            print("[权限验证] 用户未登录，重定向到登录页面")
            return redirect(url_for('login'))
        if session.get('role') != 'admin':
            print("[权限验证] 用户无管理员权限，拒绝访问")
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function
