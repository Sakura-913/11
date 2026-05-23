import pymysql
from dbutils.pooled_db import PooledDB
from config import Config

class MySQLPool:
    _instance = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            print("[数据库连接池] 创建连接池实例...")
            cls._instance = super(MySQLPool, cls).__new__(cls)
            cls._instance._pool = None
        return cls._instance
    
    def _initialize_pool(self):
        """延迟初始化连接池"""
        if not self._initialized:
            print("[数据库连接池] 正在初始化连接池...")
            self._pool = PooledDB(
                creator=pymysql,
                maxconnections=Config.DB_POOL_MAX_CONNECTIONS,
                mincached=Config.DB_POOL_MIN_CACHED,
                maxcached=Config.DB_POOL_MAX_CACHED,
                maxshared=Config.DB_POOL_MAX_SHARED,
                blocking=Config.DB_POOL_BLOCKING,
                maxusage=Config.DB_POOL_MAX_USAGE,
                setsession=[],
                ping=1,
                host=Config.MYSQL_HOST,
                port=Config.MYSQL_PORT,
                user=Config.MYSQL_USER,
                password=Config.MYSQL_PASSWORD,
                database=Config.MYSQL_DATABASE,
                charset=Config.MYSQL_CHARSET,
                cursorclass=pymysql.cursors.DictCursor
            )
            print(f"[数据库连接池] 连接池初始化成功")
            print(f"[数据库连接池] 配置: host={Config.MYSQL_HOST}, port={Config.MYSQL_PORT}, database={Config.MYSQL_DATABASE}")
            self._initialized = True
    
    def get_connection(self):
        if not self._initialized:
            self._initialize_pool()
        return self._pool.connection()
    
    def execute_query(self, sql, params=None):
        if not self._initialized:
            self._initialize_pool()
        conn = None
        cursor = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            print(f"[数据库查询] SQL: {sql}")
            if params:
                print(f"[数据库查询] 参数: {params}")
            cursor.execute(sql, params or ())
            result = cursor.fetchall()
            print(f"[数据库查询] 结果: 返回 {len(result)} 条记录")
            return result
        except Exception as e:
            print(f"[数据库查询错误] {type(e).__name__}: {e}")
            raise e
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def execute_update(self, sql, params=None):
        if not self._initialized:
            self._initialize_pool()
        conn = None
        cursor = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(sql, params or ())
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def execute_insert(self, sql, params=None):
        if not self._initialized:
            self._initialize_pool()
        conn = None
        cursor = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(sql, params or ())
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def call_procedure(self, proc_name, params=None):
        if not self._initialized:
            self._initialize_pool()
        conn = None
        cursor = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            print(f"[存储过程调用] 名称: {proc_name}")
            if params:
                print(f"[存储过程调用] 参数: {params}")
            cursor.callproc(proc_name, params or ())
            result = cursor.fetchall()
            print(f"[存储过程调用] 结果: {result}")
            conn.commit()
            return result
        except Exception as e:
            print(f"[存储过程调用错误] {type(e).__name__}: {e}")
            if conn:
                conn.rollback()
            raise e
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

mysql_pool = MySQLPool()
