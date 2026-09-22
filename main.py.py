import os
import threading
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.utils import get_color_from_hex
from kivy.core.window import Window
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRaisedButton
from kivymd.uix.list import OneLineAvatarIconListItem, IconLeftWidget
from kivymd.uix.navigationdrawer import MDNavigationDrawer, MDNavigationDrawerMenu
from openai import OpenAI
import webbrowser

# ─── Кастомный пузырь сообщения ───
class ChatBubble(MDBoxLayout):
    def __init__(self, text="", is_user=False, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.is_user = is_user


class ChatScreen(MDBoxLayout):
    pass


class AIChatApp(MDApp):
    # ─── Цвета ───
    bar_color = get_color_from_hex("#1F1F2E")
    bubble_user_color = get_color_from_hex("#3D5AFE")   # синий — пользователь
    bubble_ai_color = get_color_from_hex("#2A2A3C")     # тёмно-серый — ИИ
    accent_color = get_color_from_hex("#00E5FF")        # голубой акцент
    bg_color = get_color_from_hex("#12121A")            # фон окна

    def build(self):
        self.title = "AI Assistant"
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Indigo"
        self.theme_cls.accent_palette = "Cyan"
        Window.clearcolor = self.bg_color

        # ─── Hypereal API ───
        self.api_key = os.environ.get("HYPEREAL_API_KEY", "ck_c6964c93749d11092a3975c39a8d62034a4c3bc86803c713f8ff24f29e55d045")
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://hypereal.cloud/api/v1"
        )
        self.messages = [
            {"role": "system",
             "content": "Ты — дружелюбный и умный ИИ-ассистент в мобильном приложении. Отвечай кратко, полезно и по делу."}
        ]

        # ─── Загружаем KV ───
        Builder.load_file("chat.kv")
        self.chat_screen = ChatScreen()

        # ─── Navigation Drawer ───
        self.nav_drawer = self.build_nav_drawer()

        root = MDBoxLayout()
        root.add_widget(self.chat_screen)
        root.add_widget(self.nav_drawer)
        return root

    # ─── Боковое меню ───
    def build_nav_drawer(self):
        menu = MDNavigationDrawerMenu()

        # Заголовок
        header = MDBoxLayout(orientation="vertical", padding=dp(16), spacing=dp(8),
                             size_hint_y=None, height=dp(140))
        header.add_widget(MDLabel(text="🤖 AI Assistant", font_style="H5",
                                   theme_text_color="Custom", text_color=self.accent_color))
        header.add_widget(MDLabel(text="Powered by ziggy", font_style="Caption",
                                   theme_text_color="Secondary"))
        menu.add_widget(header)

        # Пункт: Новый чат
        item_new = OneLineAvatarIconListItem(text="Новый чат",
                                             on_release=lambda x: self.new_chat_and_close())
        item_new.add_widget(IconLeftWidget(icon="plus-circle-outline"))
        menu.add_widget(item_new)

        # Пункт: Очистить историю
        item_clear = OneLineAvatarIconListItem(text="Очистить историю",
                                               on_release=lambda x: self.clear_chat())
        item_clear.add_widget(IconLeftWidget(icon="trash-can-outline"))
        menu.add_widget(item_clear)

        # Пункт: Поддержка (Telegram)
        item_support = OneLineAvatarIconListItem(
            text="💬 Поддержка (Telegram)",
            on_release=lambda x: self.open_telegram()
        )
        item_support.add_widget(IconLeftWidget(icon="lifebuoy"))
        menu.add_widget(item_support)

        # Пункт: О приложении
        item_about = OneLineAvatarIconListItem(text="О приложении",
                                               on_release=lambda x: self.show_about())
        item_about.add_widget(IconLeftWidget(icon="information-outline"))
        menu.add_widget(item_about)

        drawer = MDNavigationDrawer(
            menu,
            radius=(0, dp(16), dp(16), 0),
            md_bg_color=self.bar_color
        )
        return drawer

    # ─── Управление ───
    def toggle_nav(self):
        self.nav_drawer.set_state("toggle")

    def open_menu(self):
        self.show_about()

    def open_telegram(self):
        webbrowser.open("https://t.me/Ziggy_offic")
        self.nav_drawer.set_state("close")

    def new_chat(self):
        self.messages = [self.messages[0]]  # оставляем только system
        self.chat_screen.ids.chat_container.clear_widgets()
        self.add_bubble("👋 Привет! Чем могу помочь?", is_user=False)
        self.add_bubble("💬 Нажми на кнопку поддержки в меню (☰), чтобы связаться с разработчиком.",
                        is_user=False)

    def new_chat_and_close(self):
        self.new_chat()
        self.nav_drawer.set_state("close")

    def clear_chat(self):
        self.new_chat()
        self.nav_drawer.set_state("close")

    def show_about(self):
        dialog = MDDialog(
            title="AI Assistant",
            text="Версия 1.0\n\nУмный чат с ИИ на базе Hypereal API.\n\n"
                 "Автор: Ziggy\nПоддержка: t.me/Ziggy_offic",
            buttons=[
                MDFlatButton(text="ЗАКРЫТЬ", on_release=lambda x: dialog.dismiss()),
                MDRaisedButton(text="TELEGRAM", on_release=lambda x: (dialog.dismiss(), self.open_telegram()))
            ]
        )
        dialog.open()

    # ─── Пузыри ───
    def add_bubble(self, text, is_user=False):
        bubble = ChatBubble(text=text, is_user=is_user)
        self.chat_screen.ids.chat_container.add_widget(bubble)
        Clock.schedule_once(lambda dt: self.scroll_to_bottom(), 0.1)

    def scroll_to_bottom(self):
        sv = self.chat_screen.ids.scroll
        sv.scroll_y = 0

    # ─── Отправка ───
    def send_message(self):
        field = self.chat_screen.ids.input_field
        user_text = field.text.strip()
        if not user_text:
            return
        field.text = ""

        self.add_bubble(user_text, is_user=True)
        self.add_bubble("✍️ Печатаю...", is_user=False)

        self.messages.append({"role": "user", "content": user_text})
        threading.Thread(target=self.ask_ai, daemon=True).start()

    def ask_ai(self):
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=self.messages,
                temperature=0.7,
            )
            ai_reply = response.choices[0].message.content
            self.messages.append({"role": "assistant", "content": ai_reply})

            # Удаляем "Печатаю..."
            Clock.schedule_once(lambda dt: self._replace_typing(ai_reply))

        except Exception as e:
            Clock.schedule_once(lambda dt: self._replace_typing(f"❌ Ошибка: {str(e)}"))

    def _replace_typing(self, text):
        container = self.chat_screen.ids.chat_container
        if len(container.children) > 0:
            container.remove_widget(container.children[0])
        self.add_bubble(text, is_user=False)


if __name__ == "__main__":
    AIChatApp().run()