"""
主菜单模块
"""
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSpacerItem, QSizePolicy
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QPainter, QColor, QLinearGradient
from src.utils.logger import logger


class MainMenu(QWidget):
    """主菜单界面"""

    # 信号：开始游戏
    start_game = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        logger.info("主菜单初始化")

    def init_ui(self):
        """初始化UI"""
        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(50, 50, 50, 50)

        # 标题
        title_label = QLabel("贪吃蛇大作战")
        title_font = QFont("Arial", 36, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #4CAF50;")
        main_layout.addWidget(title_label)

        # 副标题
        subtitle_label = QLabel("Snake Battle")
        subtitle_font = QFont("Arial", 14)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setStyleSheet("color: #888888;")
        main_layout.addWidget(subtitle_label)

        # 弹簧
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # 按钮容器 - 使用水平布局来居中
        button_container = QWidget()
        button_layout = QVBoxLayout(button_container)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(0, 0, 0, 0)

        # 开始游戏按钮（绿色渐变）
        self.start_button = self.create_button("开始游戏", "start")
        self.start_button.clicked.connect(self.on_start_game)
        button_layout.addWidget(self.start_button)

        # 设置按钮
        self.settings_button = self.create_button("游戏设置")
        self.settings_button.clicked.connect(self.on_settings)
        button_layout.addWidget(self.settings_button)

        # 排行榜按钮
        self.leaderboard_button = self.create_button("排行榜")
        self.leaderboard_button.clicked.connect(self.on_leaderboard)
        button_layout.addWidget(self.leaderboard_button)

        # 帮助按钮
        self.help_button = self.create_button("帮助")
        self.help_button.clicked.connect(self.on_help)
        button_layout.addWidget(self.help_button)

        # 关于按钮
        self.about_button = self.create_button("关于")
        self.about_button.clicked.connect(self.on_about)
        button_layout.addWidget(self.about_button)

        # 退出按钮（红色渐变）
        self.quit_button = self.create_button("退出游戏", "quit")
        self.quit_button.clicked.connect(self.on_quit)
        button_layout.addWidget(self.quit_button)

        # 将按钮容器添加到主布局（居中）
        button_wrapper = QHBoxLayout()
        button_wrapper.addStretch()
        button_wrapper.addWidget(button_container)
        button_wrapper.addStretch()
        main_layout.addLayout(button_wrapper)

        # 弹簧
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # 版权信息
        copyright_label = QLabel("© 2026 Snake Battle")
        copyright_label.setAlignment(Qt.AlignCenter)
        copyright_label.setStyleSheet("color: #666666;")
        main_layout.addWidget(copyright_label)

    def create_button(self, text, button_type="default"):
        """创建样式统一的按钮"""
        button = QPushButton(text)
        button.setFixedSize(220, 50)

        # 字体
        font = QFont("Microsoft YaHei", 13)
        button.setFont(font)

        # 根据类型设置不同的颜色
        colors = {
            "default": {
                "normal": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #667eea, stop:1 #764ba2)",
                "hover": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5a6fd6, stop:1 #6a4190)",
                "pressed": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4e5eba, stop:1 #5c357c)",
            },
            "start": {
                "normal": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #11998e, stop:1 #38ef7d)",
                "hover": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0f877d, stop:1 #32d96d)",
                "pressed": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0d786d, stop:1 #2cc05d)",
            },
            "quit": {
                "normal": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #eb3349, stop:1 #f45c43)",
                "hover": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #d92b3d, stop:1 #d94c33)",
                "pressed": "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #c02333, stop:1 #c03c2b)",
            }
        }

        color = colors.get(button_type, colors["default"])

        # 样式
        button.setStyleSheet(f"""
            QPushButton {{
                background: {color['normal']};
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px;
            }}
            QPushButton:hover {{
                background: {color['hover']};
            }}
            QPushButton:pressed {{
                background: {color['pressed']};
            }}
        """)

        return button

    def on_start_game(self):
        """开始游戏"""
        logger.info("点击开始游戏")
        self.start_game.emit()

    def on_settings(self):
        """设置"""
        logger.info("点击设置")

    def on_leaderboard(self):
        """排行榜"""
        logger.info("点击排行榜")

    def on_help(self):
        """帮助"""
        logger.info("点击帮助")

    def on_about(self):
        """关于"""
        logger.info("点击关于")

    def on_quit(self):
        """退出"""
        logger.info("点击退出")
        from PyQt5.QtWidgets import QApplication
        QApplication.instance().quit()
