"""
日志工具模块
"""
import logging
import os
import sys
from datetime import datetime


def setup_logger(name="SnakeBattle", log_dir="logs"):
    """配置日志系统"""

    # 创建日志目录
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # 日志文件名包含日期和时间
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    log_file = os.path.join(log_dir, f"snake_battle_{timestamp}.log")

    # 错误日志文件
    error_log_file = os.path.join(log_dir, f"snake_battle_error.log")

    # 创建logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加handler
    if logger.handlers:
        return logger

    # 详细格式化 - 包含文件名和行号
    detailed_formatter = logging.Formatter(
        '%(asctime)s [%(levelname)s] %(filename)s:%(lineno)d - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 简洁格式化 - 用于控制台
    simple_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )

    # 文件Handler - 记录所有DEBUG级别日志
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(detailed_formatter)

    # 错误日志Handler - 只记录错误和异常
    error_handler = logging.FileHandler(error_log_file, encoding='utf-8')
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(detailed_formatter)

    # 控制台Handler - 记录INFO及以上
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(simple_formatter)

    # 添加handlers
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)

    # 记录启动信息
    logger.info(f"日志文件: {os.path.abspath(log_file)}")
    logger.info(f"错误日志: {os.path.abspath(error_log_file)}")

    # 清理旧日志文件（保留最近7天）
    clean_old_logs(log_dir, days=7)

    return logger


def clean_old_logs(log_dir, days=7):
    """清理旧日志文件"""
    try:
        if not os.path.exists(log_dir):
            return

        now = datetime.now()
        for filename in os.listdir(log_dir):
            if filename.startswith('snake_battle_') and filename.endswith('.log'):
                filepath = os.path.join(log_dir, filename)
                file_time = datetime.fromtimestamp(os.path.getmtime(filepath))
                if (now - file_time).days > days:
                    os.remove(filepath)
                    logger = logging.getLogger("SnakeBattle")
                    logger.debug(f"已删除旧日志: {filename}")
    except Exception as e:
        pass  # 忽略清理错误


# 创建全局logger实例
logger = setup_logger()
