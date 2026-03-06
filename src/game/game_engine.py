"""
游戏引擎模块 - 核心游戏逻辑
"""
from src.game.snake import Snake, Direction
from src.game.food import Food
from src.utils.logger import logger


class GameEngine:
    """游戏引擎类"""

    # 难度设置
    DIFFICULTY_SETTINGS = {
        'easy': {'speed': 200, 'speed_increase': 0},
        'medium': {'speed': 150, 'speed_increase': 2},
        'hard': {'speed': 100, 'speed_increase': 5},
    }

    def __init__(self, grid_width=20, grid_height=20, difficulty='medium'):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.difficulty = difficulty

        # 获取难度设置
        self.base_speed = self.DIFFICULTY_SETTINGS.get(difficulty, {}).get('speed', 150)
        self.speed_increase = self.DIFFICULTY_SETTINGS.get(difficulty, {}).get('speed_increase', 2)
        self.current_speed = self.base_speed

        # 游戏对象
        self.snake = Snake(grid_width, grid_height)
        self.food = Food(grid_width, grid_height)

        # 游戏状态
        self.score = 0
        self.is_running = False
        self.is_paused = False
        self.is_game_over = False

        # 连击计数
        self.combo = 0
        self.combo_threshold = 3  # 连续吃3个食物触发连击

        # 游戏统计
        self.food_eaten = 0
        self.play_time = 0  # 毫秒

        logger.info(f"游戏引擎初始化完成 - 难度: {difficulty}, 速度: {self.base_speed}ms")

    def start(self):
        """开始游戏"""
        self.reset()
        self.is_running = True
        self.is_paused = False
        self.is_game_over = False
        logger.info("游戏开始")

    def reset(self):
        """重置游戏"""
        self.snake.reset()
        self.score = 0
        self.current_speed = self.base_speed
        self.combo = 0
        self.food_eaten = 0
        self.play_time = 0
        self.is_game_over = False
        self.is_paused = False

        # 生成第一个食物
        self.generate_food()
        logger.info("游戏已重置")

    def generate_food(self):
        """生成食物"""
        occupied = self.snake.get_body_positions()
        return self.food.generate(occupied)

    def update(self):
        """更新游戏状态（每帧调用）"""
        if not self.is_running or self.is_paused or self.is_game_over:
            return

        # 移动蛇
        self.snake.move()

        # 检查是否吃到食物
        if self.snake.head == self.food.position:
            self.eat_food()
        else:
            # 没吃到食物，重置连击
            self.combo = 0

        # 检查碰撞
        if self.snake.check_collision():
            self.game_over()

    def eat_food(self):
        """吃到食物"""
        # 增加分数
        points = 10

        # 连击加成
        self.combo += 1
        if self.combo >= self.combo_threshold:
            combo_bonus = (self.combo - self.combo_threshold + 1) * 5
            points += combo_bonus
            logger.debug(f"连击加成: +{combo_bonus}")

        self.score += points
        self.food_eaten += 1

        # 速度递增（每吃完10个食物速度增加）
        if self.food_eaten % 10 == 0 and self.speed_increase > 0:
            self.current_speed = max(50, self.current_speed - self.speed_increase)
            logger.debug(f"速度增加: {self.current_speed}ms")

        # 移除食物并生成新的
        self.food.remove()
        self.generate_food()

        logger.debug(f"吃到食物，分数: {self.score}, 长度: {self.snake.length}")

    def game_over(self):
        """游戏结束"""
        self.is_game_over = True
        self.is_running = False
        logger.info(f"游戏结束 - 最终分数: {self.score}, 长度: {self.snake.length}")

    def pause(self):
        """暂停游戏"""
        if self.is_running and not self.is_game_over:
            self.is_paused = True
            logger.info("游戏暂停")

    def resume(self):
        """继续游戏"""
        if self.is_running and self.is_paused:
            self.is_paused = False
            logger.info("游戏继续")

    def toggle_pause(self):
        """切换暂停状态"""
        if self.is_paused:
            self.resume()
        else:
            self.pause()

    def set_direction(self, direction):
        """设置蛇的移动方向"""
        self.snake.set_direction(direction)

    def get_state(self):
        """获取游戏状态"""
        return {
            'is_running': self.is_running,
            'is_paused': self.is_paused,
            'is_game_over': self.is_game_over,
            'score': self.score,
            'snake': self.snake,
            'food': self.food,
            'speed': self.current_speed,
        }
