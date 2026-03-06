"""
游戏画布模块 - 游戏画面渲染
"""
from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import QTimer, Qt, QRect, QSize
from PyQt5.QtGui import QPainter, QColor, QBrush, QPen, QFont
from src.game.game_engine import GameEngine
from src.game.snake import Direction
from src.utils.logger import logger


class GameCanvas(QWidget):
    """游戏画布类"""

    # 颜色配置
    COLORS = {
        'background': '#1a1a2e',      # 深蓝色背景
        'grid': '#3a3a5e',           # 更亮的网格线
        'snake_head': '#00ff88',     # 亮绿色蛇头
        'snake_body': '#00cc70',     # 蛇身
        'food': '#ff6b6b',           # 红色食物
        'text': '#ffffff',
    }

    MIN_CELL_SIZE = 20  # 最小格子大小
    MAX_CELL_SIZE = 40  # 最大格子大小

    def __init__(self, parent=None, grid_width=20, grid_height=20):
        super().__init__(parent)
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.cell_size = self.MIN_CELL_SIZE

        # 不再固定大小，让它自适应
        self.update_cell_size()

        # 创建游戏引擎
        self.game = GameEngine(grid_width, grid_height)

        # 游戏计时器
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.game_update)

        # 按键状态
        self.keys_pressed = set()

        # 设置焦点策略
        self.setFocusPolicy(Qt.StrongFocus)

        logger.info(f"游戏画布初始化完成 - {grid_width}x{grid_height}")

    def update_cell_size(self):
        """根据可用空间更新格子大小"""
        # 找到最顶层的可用空间（祖父容器）
        parent = self.parent()
        if parent:
            # 尝试获取parent的parent（game_container的parent是stacked_widget）
            grandparent = parent.parent() if hasattr(parent, 'parent') else None

            # 使用可用空间最大的那个
            if grandparent:
                available_width = grandparent.width() - 40  # 减去边距
                available_height = grandparent.height() - 40
            else:
                available_width = parent.width()
                available_height = parent.height()

            # 防止负数
            available_width = max(available_width, 200)
            available_height = max(available_height, 200)

            # 计算合适的格子大小
            cell_width = available_width / self.grid_width
            cell_height = available_height / self.grid_height

            # 取较小值，确保是正方形
            new_cell_size = min(cell_width, cell_height)

            # 限制在合理范围内（放大最大尺寸限制）
            new_cell_size = max(25, min(60, new_cell_size))

            # 只有大小变化时才更新
            if abs(new_cell_size - self.cell_size) > 0.5:
                self.cell_size = new_cell_size
                # 更新部件大小
                self.setFixedSize(
                    int(self.grid_width * self.cell_size),
                    int(self.grid_height * self.cell_size)
                )

    def resizeEvent(self, event):
        """窗口大小改变时更新格子大小"""
        self.update_cell_size()
        super().resizeEvent(event)

    def sizeHint(self):
        """返回建议大小"""
        return QSize(
            int(self.grid_width * self.cell_size),
            int(self.grid_height * self.cell_size)
        )

    def start_game(self):
        """开始游戏"""
        self.game.start()
        self.start_timer()
        self.setFocus()
        logger.info("游戏画布 - 游戏开始")

    def start_timer(self):
        """启动游戏计时器"""
        self.timer.start(self.game.current_speed)

    def stop_timer(self):
        """停止游戏计时器"""
        self.timer.stop()

    def reset_game(self):
        """重置游戏"""
        self.game.reset()
        self.update()

    def game_update(self):
        """游戏更新（计时器触发）"""
        if self.game.is_running and not self.game.is_paused:
            self.game.update()
            self.update()  # 触发重绘

            if self.game.is_game_over:
                self.stop_timer()
                self.on_game_over()

    def on_game_over(self):
        """游戏结束回调"""
        logger.info(f"游戏结束 - 分数: {self.game.score}")
        # 可以在这里发出信号，让父窗口处理

    def paintEvent(self, event):
        """绘制游戏画面"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # 绘制背景
        self.draw_background(painter)

        # 绘制网格
        self.draw_grid(painter)

        # 绘制食物
        if self.game.food.exists:
            self.draw_food(painter)

        # 绘制蛇
        self.draw_snake(painter)

        # 绘制UI（分数、状态等）
        self.draw_ui(painter)

        # 绘制暂停/游戏结束覆盖层
        if self.game.is_paused:
            self.draw_paused_overlay(painter)
        elif self.game.is_game_over:
            self.draw_gameover_overlay(painter)

    def draw_background(self, painter):
        """绘制背景"""
        painter.fillRect(self.rect(), QColor(self.COLORS['background']))

    def draw_grid(self, painter):
        """绘制网格"""
        painter.setPen(QPen(QColor(self.COLORS['grid']), 1))

        # 垂直线
        for x in range(self.grid_width + 1):
            painter.drawLine(
                int(x * self.cell_size), 0,
                int(x * self.cell_size), int(self.grid_height * self.cell_size)
            )

        # 水平线
        for y in range(self.grid_height + 1):
            painter.drawLine(
                0, int(y * self.cell_size),
                int(self.grid_width * self.cell_size), int(y * self.cell_size)
            )

    def draw_snake(self, painter):
        """绘制蛇"""
        snake = self.game.snake

        # 绘制蛇身
        for i, segment in enumerate(snake.body):
            # 蛇头用不同颜色
            if i == 0:
                color = QColor(self.COLORS['snake_head'])
            else:
                # 渐变效果：身体越后面颜色越淡
                color = QColor(self.COLORS['snake_body'])
                fade = max(100, 255 - i * 10)
                color.setAlpha(fade)

            painter.setBrush(QBrush(color))
            painter.setPen(Qt.NoPen)

            # 绘制圆形
            rect = QRect(
                int(segment.x() * self.cell_size + 1),
                int(segment.y() * self.cell_size + 1),
                int(self.cell_size - 2),
                int(self.cell_size - 2)
            )
            painter.drawEllipse(rect)

    def draw_food(self, painter):
        """绘制食物"""
        food = self.game.food

        painter.setBrush(QBrush(QColor(self.COLORS['food'])))
        painter.setPen(Qt.NoPen)

        # 绘制圆形
        rect = QRect(
            int(food.x * self.cell_size + 2),
            int(food.y * self.cell_size + 2),
            int(self.cell_size - 4),
            int(self.cell_size - 4)
        )
        painter.drawEllipse(rect)

    def draw_ui(self, painter):
        """绘制UI信息"""
        # 使用带透明度的白色字体
        text_color = QColor(255, 255, 255, 200)  # 白色，透明度200/255
        painter.setPen(text_color)

        # 根据格子大小动态调整字体
        font_size = max(12, int(self.cell_size * 0.6))
        ui_font = QFont()
        ui_font.setFamily("Microsoft YaHei")
        ui_font.setPointSize(font_size)
        painter.setFont(ui_font)

        # 文字位置也根据格子大小调整
        y_spacing = int(self.cell_size * 1.2)

        # 分数
        score_text = f"分数: {self.game.score}"
        painter.drawText(10, y_spacing, score_text)

        # 长度
        length_text = f"长度: {self.game.snake.length}"
        painter.drawText(10, y_spacing * 2, length_text)

        # 速度/难度
        speed_text = f"速度: {self.game.current_speed}ms"
        painter.drawText(10, y_spacing * 3, speed_text)

    def draw_paused_overlay(self, painter):
        """绘制暂停覆盖层"""
        # 半透明背景
        painter.fillRect(self.rect(), QColor(0, 0, 0, 128))

        # 暂停文字
        painter.setPen(QColor(self.COLORS['text']))
        paused_font = QFont()
        paused_font.setFamily("Microsoft YaHei")
        paused_font.setPointSize(24)
        paused_font.setBold(True)
        painter.setFont(paused_font)
        painter.drawText(self.rect(), Qt.AlignCenter, "已暂停\n按ESC继续")

    def draw_gameover_overlay(self, painter):
        """绘制游戏结束覆盖层"""
        # 半透明背景
        painter.fillRect(self.rect(), QColor(0, 0, 0, 150))

        # 获取画布中心
        center_x = self.width() // 2
        center_y = self.height() // 2

        # 游戏结束文字
        painter.setPen(QColor(self.COLORS['text']))
        title_font = QFont()
        title_font.setFamily("Microsoft YaHei")
        title_font.setPointSize(28)
        title_font.setBold(True)
        painter.setFont(title_font)
        title_rect = QRect(0, center_y - 100, self.width(), 50)
        painter.drawText(title_rect, Qt.AlignCenter, "游戏结束")

        # 分数
        score_font = QFont()
        score_font.setFamily("Microsoft YaHei")
        score_font.setPointSize(20)
        painter.setFont(score_font)
        score_rect = QRect(0, center_y - 40, self.width(), 40)
        painter.drawText(score_rect, Qt.AlignCenter, f"最终分数: {self.game.score}")

        # 长度
        length_rect = QRect(0, center_y, self.width(), 40)
        painter.drawText(length_rect, Qt.AlignCenter, f"蛇长: {self.game.snake.length}")

        # 重新开始提示
        hint_font = QFont()
        hint_font.setFamily("Microsoft YaHei")
        hint_font.setPointSize(16)
        painter.setFont(hint_font)
        hint_rect = QRect(0, center_y + 60, self.width(), 40)
        painter.drawText(hint_rect, Qt.AlignCenter, "按 R 键重新开始")

    def keyPressEvent(self, event):
        """键盘按键事件"""
        key = event.key()

        if key == Qt.Key_Escape:
            # ESC暂停/继续
            if self.game.is_running:
                self.game.toggle_pause()
                if self.game.is_paused:
                    self.stop_timer()
                else:
                    self.start_timer()
                self.update()
        elif key == Qt.Key_Up or key == Qt.Key_W:
            self.game.set_direction(Direction.UP)
        elif key == Qt.Key_Right or key == Qt.Key_D:
            self.game.set_direction(Direction.RIGHT)
        elif key == Qt.Key_Down or key == Qt.Key_S:
            self.game.set_direction(Direction.DOWN)
        elif key == Qt.Key_Left or key == Qt.Key_A:
            self.game.set_direction(Direction.LEFT)
        elif key == Qt.Key_R:
            # R键重新开始
            if self.game.is_game_over:
                self.reset_game()
                self.start_game()

        super().keyPressEvent(event)
