"""
数据库模块 - SQLite连接和数据操作
"""
import sqlite3
import os
from src.utils.logger import logger


class Database:
    """数据库管理类"""

    def __init__(self, db_path="data/snake_battle.db"):
        """初始化数据库连接"""
        self.db_path = db_path
        self.conn = None
        self.connect()
        self.create_tables()

    def connect(self):
        """建立数据库连接"""
        try:
            # 确保目录存在
            db_dir = os.path.dirname(self.db_path)
            if db_dir and not os.path.exists(db_dir):
                os.makedirs(db_dir)

            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row
            logger.info(f"数据库连接成功: {self.db_path}")
        except sqlite3.Error as e:
            logger.error(f"数据库连接失败: {e}")
            raise

    def create_tables(self):
        """创建数据表"""
        cursor = self.conn.cursor()

        # 游戏设置表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """)

        # 分数记录表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL,
                difficulty TEXT NOT NULL,
                play_time INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 最高分记录表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS high_scores (
                difficulty TEXT PRIMARY KEY,
                score INTEGER NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        self.conn.commit()
        logger.info("数据库表创建成功")

    def get_setting(self, key, default=None):
        """获取设置"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row['value'] if row else default

    def set_setting(self, key, value):
        """保存设置"""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
            (key, str(value))
        )
        self.conn.commit()

    def save_score(self, score, difficulty, play_time=0):
        """保存分数记录"""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO scores (score, difficulty, play_time) VALUES (?, ?, ?)",
            (score, difficulty, play_time)
        )
        self.conn.commit()

    def get_high_score(self, difficulty):
        """获取最高分"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT score FROM high_scores WHERE difficulty = ?",
            (difficulty,)
        )
        row = cursor.fetchone()
        return row['score'] if row else 0

    def update_high_score(self, difficulty, score):
        """更新最高分"""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO high_scores (difficulty, score, updated_at) VALUES (?, ?, CURRENT_TIMESTAMP)",
            (difficulty, score)
        )
        self.conn.commit()

    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()
            logger.info("数据库连接已关闭")


# 全局数据库实例
_db_instance = None


def get_database():
    """获取数据库实例（单例）"""
    global _db_instance
    if _db_instance is None:
        _db_instance = Database()
    return _db_instance
