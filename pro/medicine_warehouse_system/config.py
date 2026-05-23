import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # MySQL配置
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'localhost'
    MYSQL_PORT = int(os.environ.get('MYSQL_PORT') or 3306)
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'root'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or '123456'
    MYSQL_DATABASE = os.environ.get('MYSQL_DATABASE') or 'medicine_warehouse'
    MYSQL_CHARSET = 'utf8'
    
    # MySQL连接池配置
    DB_POOL_MIN_CACHED = 2
    DB_POOL_MAX_CACHED = 5
    DB_POOL_MAX_SHARED = 5
    DB_POOL_MAX_CONNECTIONS = 10
    DB_POOL_BLOCKING = True
    DB_POOL_MAX_USAGE = 0
    DB_POOL_RESET = True
    
    # 分页配置
    ITEMS_PER_PAGE = 20
    
    # 日志配置
    LOG_LEVEL = 'INFO'
    LOG_FILE = 'logs/app.log'
