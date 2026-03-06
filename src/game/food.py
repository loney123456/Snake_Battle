"""
食物模块 - 食物生成和管理
"""
import random
from PyQt5.QtCore import QPoint
from src.utils.logger import logger


class Food:
    """食物类"""

    def __init__(self, grid_width=20, grid_height=20):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.position = QPoint(-1, -1)
        self.exists = False

    def generate(self, occupied_positions=None):
        """生成食物"""
        if occupied_positions is None:
            occupied_positions = []

        # 随机生成位置
        max_attempts = 100
        for _ in range(max_attempts):
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)

            # 检查是否与蛇身重叠
            if (x, y) not in occupied_positions:
                self.position = QPoint(x, y)
                self.exists = True
                logger.debug(f"食物生成于: ({x}, {y})")
                return True

        logger.warning("无法生成食物：没有空位")
        return False

    def remove(self):
        """移除食物"""
        self.exists = False
        self.position = QPoint(-1, -1)

    @property
    def x(self):
        return self.position.x()

    @property
    def y(self):
        return self.position.y()
