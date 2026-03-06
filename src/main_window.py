"""
主窗口模块
"""
from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QMessageBox, QStackedWidget
from PyQt5.QtCore import Qt
from src.ui.main_menu import MainMenu
from src.game.game_canvas import GameCanvas
from src.utils.logger import logger


class MainWindow(QMainWindow):
    """游戏主窗口"""

    def __init__(self):
        super().__init__()
        self.game_canvas = None
        self.init_ui()
        logger.info("主窗口初始化完成")

    def init_ui(self):
        """初始化UI"""
        # 设置窗口标题
        self.setWindowTitle("贪吃蛇大作战 - Snake Battle")

        # 设置窗口大小
        self.resize(900, 700)
        self.setMinimumSize(600, 500)

        # 设置中央部件
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # 创建主布局
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        # 创建 stacked widget 用于切换界面
        self.stacked_widget = QStackedWidget()
        self.main_layout.addWidget(self.stacked_widget)

        # 创建主菜单
        self.main_menu = MainMenu()
        self.main_menu.start_game.connect(self.start_game)
        self.stacked_widget.addWidget(self.main_menu)

        # 窗口居中显示
        self.center()

    def center(self):
        """窗口居中显示"""
        screen = self.screen()
        if screen:
            geometry = screen.availableGeometry()
            x = (geometry.width() - self.width()) // 2
            y = (geometry.height() - self.height()) // 2
            self.move(x, y)

    def start_game(self):
        """开始游戏"""
        logger.info("开始游戏")

        # 如果游戏画布不存在，创建它
        if self.game_canvas is None:
            self.game_canvas = GameCanvas(
                grid_width=20,
                grid_height=20
            )
            self.game_canvas.setFocusPolicy(Qt.StrongFocus)

            # 创建游戏画布容器（用于居中和自适应）
            self.game_container = QWidget()
            from PyQt5.QtWidgets import QGridLayout
            game_layout = QGridLayout(self.game_container)
            game_layout.setContentsMargins(20, 20, 20, 20)  # 边距
            game_layout.setSpacing(0)
            game_layout.addWidget(self.game_canvas, 0, 0)  # 默认居中

            self.stacked_widget.addWidget(self.game_container)

        # 切换到游戏画布容器
        self.stacked_widget.setCurrentWidget(self.game_container)

        # 更新画布大小（适应新窗口）
        self.game_canvas.update_cell_size()

        # 开始游戏
        self.game_canvas.start_game()

    def show_main_menu(self):
        """显示主菜单"""
        logger.info("返回主菜单")

        # 停止游戏
        if self.game_canvas:
            self.game_canvas.stop_timer()

        # 切换回主菜单
        self.stacked_widget.setCurrentWidget(self.main_menu)

    def closeEvent(self, event):
        """关闭事件"""
        reply = QMessageBox.question(
            self,
            '退出确认',
            '确定要退出游戏吗？',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            logger.info("用户退出游戏")
            event.accept()
        else:
            event.ignore()

    def keyPressEvent(self, event):
        """键盘按键事件"""
        # ESC键返回主菜单（在游戏画布时）
        if event.key() == Qt.Key_Escape:
            if hasattr(self, 'game_container') and self.stacked_widget.currentWidget() == self.game_container:
                self.show_main_menu()
            else:
                self.close()
        super().keyPressEvent(event)

    def resizeEvent(self, event):
        """窗口大小改变时更新游戏画布"""
        super().resizeEvent(event)
        # 如果游戏画布存在且当前正在显示，则更新大小
        if self.game_canvas and hasattr(self, 'game_container'):
            if self.stacked_widget.currentWidget() == self.game_container:
                self.game_canvas.update_cell_size()
                self.game_canvas.update()
