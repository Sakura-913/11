"""
认证工具类
提供密码处理功能
"""

class AuthUtils:
    """认证工具类"""
    
    @staticmethod
    def hash_password(password):
        """
        密码处理（直接返回原密码）
        
        Args:
            password: 原始密码
            
        Returns:
            str: 原始密码
        """
        print(f"[密码处理] 直接存储密码")
        return password
    
    @staticmethod
    def verify_password(password, stored_password):
        """
        验证密码
        
        Args:
            password: 用户输入的密码
            stored_password: 存储的密码
            
        Returns:
            bool: 验证是否通过
        """
        print(f"[密码验证] 开始验证密码")
        is_valid = password == stored_password
        print(f"[密码验证] 密码验证{'成功' if is_valid else '失败'}")
        return is_valid
