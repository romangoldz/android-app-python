from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window
import random

class ClickerGame(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        
        # Налаштування вікна
        Window.size = (400, 600)
        
        # Рахунок та час
        self.score = 0
        self.time_left = 30  # секунд
        self.game_active = False
        self.target_button = None
        
        # Верхня панель з рахунком та часом
        self.top_panel = BoxLayout(size_hint=(1, 0.15), spacing=10, padding=10)
        
        self.score_label = Label(text='Рахунок: 0', font_size='24sp', bold=True)
        self.timer_label = Label(text='Час: 30', font_size='24sp', bold=True)
        self.start_button = Button(text='Старт', font_size='20sp', size_hint=(0.3, 1))
        self.start_button.bind(on_press=self.start_game)
        
        self.top_panel.add_widget(self.score_label)
        self.top_panel.add_widget(self.timer_label)
        self.top_panel.add_widget(self.start_button)
        
        # Ігрове поле
        self.game_area = BoxLayout(size_hint=(1, 0.85), spacing=5, padding=5)
        
        # Створюємо сітку 3x3 з кнопок
        self.buttons = []
        for i in range(3):
            row = BoxLayout(spacing=5)
            for j in range(3):
                btn = Button(text='', font_size='30sp', background_color=[0.2, 0.6, 0.8, 1])
                btn.bind(on_press=self.on_button_press)
                row.add_widget(btn)
                self.buttons.append(btn)
            self.game_area.add_widget(row)
        
        self.add_widget(self.top_panel)
        self.add_widget(self.game_area)
        
        # Таймер для оновлення
        self.clock_event = None
    
    def start_game(self, instance):
        if self.game_active:
            return
        
        # Скидаємо гру
        self.score = 0
        self.time_left = 30
        self.game_active = True
        self.start_button.text = 'Гра йде...'
        self.start_button.disabled = True
        
        # Очищаємо всі кнопки
        for btn in self.buttons:
            btn.text = ''
            btn.background_color = [0.2, 0.6, 0.8, 1]
        
        # Запускаємо таймери
        if self.clock_event:
            self.clock_event.cancel()
        
        self.clock_event = Clock.schedule_interval(self.update_game, 1.0 / 60)
        Clock.schedule_once(self.spawn_target, 0.5)
    
    def spawn_target(self, dt):
        if not self.game_active:
            return
        
        # Вибираємо випадкову кнопку
        if self.target_button:
            # Якщо була активна ціль, знімаємо її
            self.target_button.text = ''
            self.target_button.background_color = [0.2, 0.6, 0.8, 1]
        
        # Вибираємо нову кнопку
        available = [btn for btn in self.buttons if btn.text == '']
        if available:
            self.target_button = random.choice(available)
            self.target_button.text = '🎯'
            self.target_button.background_color = [0.8, 0.2, 0.2, 1]
            
            # Через 2 секунди зникне, якщо не натиснули
            Clock.schedule_once(self.despawn_target, 2)
    
    def despawn_target(self, dt):
        if self.target_button and self.game_active:
            self.target_button.text = ''
            self.target_button.background_color = [0.2, 0.6, 0.8, 1]
            self.target_button = None
            # Створюємо нову ціль через 0.5 секунди
            Clock.schedule_once(self.spawn_target, 0.5)
    
    def on_button_press(self, instance):
        if not self.game_active:
            return
        
        if instance == self.target_button:
            # Попали в ціль!
            self.score += 1
            self.score_label.text = f'Рахунок: {self.score}'
            
            # Знімаємо ціль
            instance.text = ''
            instance.background_color = [0.2, 0.6, 0.8, 1]
            self.target_button = None
            
            # Створюємо нову ціль швидше
            Clock.schedule_once(self.spawn_target, 0.3)
    
    def update_game(self, dt):
        if not self.game_active:
            return
        
        # Оновлюємо таймер (кожну секунду)
        self.time_left -= dt
        if self.time_left <= 0:
            self.time_left = 0
            self.timer_label.text = 'Час: 0'
            self.end_game()
            return
        
        # Оновлюємо відображення часу тільки коли змінюється ціла секунда
        if int(self.time_left) != int(self.time_left + dt):
            self.timer_label.text = f'Час: {int(self.time_left)}'
    
    def end_game(self):
        self.game_active = False
        self.start_button.text = 'Грати знову'
        self.start_button.disabled = False
        
        # Зупиняємо таймер
        if self.clock_event:
            self.clock_event.cancel()
            self.clock_event = None
        
        # Ховаємо ціль
        if self.target_button:
            self.target_button.text = ''
            self.target_button.background_color = [0.2, 0.6, 0.8, 1]
            self.target_button = None
        
        # Показуємо результат
        for btn in self.buttons:
            btn.text = ''
        
        # Додаємо повідомлення про перемогу/поразку
        if self.score >= 15:
            message = f'🏆 Перемога! {self.score} очок!'
        else:
            message = f'😔 Спробуй ще! {self.score} очок'
        
        # Виводимо на центральну кнопку
        self.buttons[4].text = message
        self.buttons[4].background_color = [0.8, 0.8, 0.2, 1]

class MyApp(App):
    def build(self):
        return ClickerGame()

if __name__ == '__main__':
    MyApp().run()
