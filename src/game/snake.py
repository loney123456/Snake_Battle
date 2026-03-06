"""
蛇模块 - 贪吃蛇的逻辑实现
"""
from PyQt5.QtCore import QPoint
from src.utils.logger import logger


class Direction:
    """方向常量"""
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3



class Snake:
    """贪吃蛇类"""

    def __init__(self, grid_width=20, grid_height=20, start_length=3):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.start_length = start_length

        # 初始化蛇身（从中间开始）
        self.reset()

    def reset(self):
        """重置蛇到初始状态"""
        # 蛇头位置（屏幕中间）
        center_x = self.grid_width // 2
        center_y = self.grid_height // 2

        # 蛇身列表（每个元素是QPoint）
        self.body = []
        for i in range(self.start_length):
            self.body.append(QPoint(center_x - i, center_y))

        # 当前方向（默认向右）
        self.direction = Direction.RIGHT

        # 下一帧的方向（防止快速按键导致掉头）
        self.next_direction = Direction.RIGHT

        # 移动间隔计数
        self.move_timer = 0

        logger.debug(f"蛇已重置，长度: {self.length}")

    @property
    def length(self):
        """获取蛇的长度"""
        return len(self.body)

    @property
    def head(self):
        """获取蛇头位置"""
        return self.body[0] if self.body else None

    def set_direction(self, direction):
        """设置移动方向（防止直接掉头）"""
        # 禁止直接反向移动
        if direction == Direction.UP and self.direction != Direction.DOWN:
            self.next_direction = direction
        elif direction == Direction.RIGHT and self.direction != Direction.LEFT:
            self.next_direction = direction
        elif direction == Direction.DOWN and self.direction != Direction.UP:
            self.next_direction = direction
        elif direction == Direction.LEFT and self.direction != Direction.RIGHT:
            self.next_direction = direction

    def move(self, grow=False):
        """移动蛇"""
        # 更新方向
        self.direction = self.next_direction

        # 计算新的蛇头位置
        head = self.head
        new_head = QPoint(head.x(), head.y())

        if self.direction == Direction.UP:
            new_head.setY(new_head.y() - 1)
        elif self.direction == Direction.RIGHT:
            new_head.setX(new_head.x() + 1)
        elif self.direction == Direction.DOWN:
            new_head.setY(new_head.y() + 1)
        elif self.direction == Direction.LEFT:
            new_head.setX(new_head.x() - 1)

        # 添加新蛇头
        self.body.insert(0, new_head)

        # 如果不成长，移除尾部
        if not grow:
            self.body.pop()

    def check_collision(self):
        """检查碰撞（撞墙或撞自己）"""
        head = self.head

        # 撞墙检测
        if (head.x() < 0 or head.x() >= self.grid_width or
                head.y() < 0 or head.y() >= self.grid_height):
            return True

        # 撞自己检测（从第4节身体开始检查，避免与蛇头相临的部分误判）
        for i in range(1, len(self.body)):
            if head == self.body[i]:
                return True

        return False

    def get_body_positions(self):
        """获取蛇身所有位置的列表（用于碰撞检测）"""
        return [(p.x(), p.y()) for p in self.body]
