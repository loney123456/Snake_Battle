"""
贪吃蛇大作战 - 主入口文件
"""
import sys
import traceback
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import qInstallMessageHandler
from src.main_window import MainWindow
from src.utils.logger import logger
from src.data.database import get_database


def qt_message_handler(msg_type, context, message):
    """Qt消息处理器"""
    if msg_type == 0:  # QtDebugMsg
        logger.debug(f"Qt: {message}")
    elif msg_type == 1:  # QtInfoMsg
        logger.info(f"Qt: {message}")
    elif msg_type == 2:  # QtWarningMsg
        logger.warning(f"Qt: {message}")
    elif msg_type == 3:  # QtCriticalMsg
        logger.critical(f"Qt: {message}")
    elif msg_type == 4:  # QtFatalMsg
        logger.critical(f"Qt Fatal: {message}")


def exception_hook(exc_type, exc_value, exc_traceback):
    """全局异常处理"""
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    # 获取完整的堆栈信息
    traceback_str = ''.join(traceback.format_exception(exc_type, exc_value, exc_traceback))

    logger.critical(
        f"未捕获的异常: {exc_type.__name__}: {exc_value}\n{traceback_str}"
    )

    # 显示错误对话框
    error_msg = f"发生错误: {exc_type.__name__}\n{exc_value}\n\n详细信息已保存到日志文件"
    QMessageBox.critical(
        None,
        "错误",
        error_msg
    )


def main():
    """主函数"""
    logger.info("=" * 50)
    logger.info("贪吃蛇大作战 - 启动")
    logger.info("=" * 50)

    # 设置Qt消息处理器
    qInstallMessageHandler(qt_message_handler)

    # 设置全局异常处理
    sys.excepthook = exception_hook

    # 创建应用
    app = QApplication(sys.argv)
    app.setApplicationName("贪吃蛇大作战")

    # 初始化数据库
    try:
        db = get_database()
        logger.info("数据库初始化成功")
    except Exception as e:
        logger.error(f"数据库初始化失败: {e}", exc_info=True)
        QMessageBox.critical(None, "错误", f"数据库初始化失败: {e}")
        return 1

    # 创建并显示主窗口
    window = MainWindow()
    window.show()

    logger.info("游戏窗口已显示")

    # 运行应用
    return_code = app.exec_()

    # 关闭数据库
    db.close()
    logger.info("游戏退出")

    return return_code


if __name__ == "__main__":
    sys.exit(main())
