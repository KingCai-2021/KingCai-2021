import os
import sys
import threading
import webbrowser
import winreg
from pathlib import Path
from waitress import serve
from app import app
import pystray
from PIL import Image, ImageDraw

class PDFToolboxTray:
    def __init__(self):
        self.server_thread = None
        self.running = False
        self.port = 5000
        self.icon = None
        
    def create_image(self):
        """创建托盘图标"""
        width = 64
        height = 64
        color1 = (0, 122, 255)
        color2 = (88, 86, 214)
        
        image = Image.new('RGB', (width, height), color1)
        dc = ImageDraw.Draw(image)
        
        # 绘制渐变效果
        for i in range(height):
            r = int(color1[0] + (color2[0] - color1[0]) * i / height)
            g = int(color1[1] + (color2[1] - color1[1]) * i / height)
            b = int(color1[2] + (color2[2] - color1[2]) * i / height)
            dc.rectangle([(0, i), (width, i+1)], fill=(r, g, b))
        
        # 绘制PDF图标
        dc.rectangle([(15, 10), (49, 54)], fill=(255, 255, 255))
        dc.text((20, 20), "PDF", fill=color1)
        
        return image
    
    def start_server(self):
        """启动Flask服务器"""
        if not self.running:
            self.running = True
            self.server_thread = threading.Thread(target=self._run_server, daemon=True)
            self.server_thread.start()
    
    def _run_server(self):
        """运行服务器"""
        try:
            print(f"PDF工具箱服务器启动在 http://localhost:{self.port}")
            serve(app, host='0.0.0.0', port=self.port, threads=4)
        except Exception as e:
            print(f"服务器启动失败: {e}")
            self.running = False
    
    def stop_server(self):
        """停止服务器"""
        self.running = False
        # 注意：waitress没有提供直接停止的方法，需要重启程序
    
    def open_browser(self, icon, item):
        """打开浏览器"""
        webbrowser.open(f'http://localhost:{self.port}')
    
    def toggle_autostart(self, icon, item):
        """切换开机自启动"""
        if self.is_autostart_enabled():
            self.disable_autostart()
        else:
            self.enable_autostart()
        # 更新菜单
        self.icon.update_menu()
    
    def is_autostart_enabled(self):
        """检查是否已启用开机自启动"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_READ
            )
            try:
                winreg.QueryValueEx(key, "PDFToolbox")
                winreg.CloseKey(key)
                return True
            except WindowsError:
                winreg.CloseKey(key)
                return False
        except:
            return False
    
    def enable_autostart(self):
        """启用开机自启动"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_SET_VALUE
            )
            exe_path = sys.executable
            winreg.SetValueEx(key, "PDFToolbox", 0, winreg.REG_SZ, exe_path)
            winreg.CloseKey(key)
            print("已启用开机自启动")
        except Exception as e:
            print(f"启用开机自启动失败: {e}")
    
    def disable_autostart(self):
        """禁用开机自启动"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_SET_VALUE
            )
            winreg.DeleteValue(key, "PDFToolbox")
            winreg.CloseKey(key)
            print("已禁用开机自启动")
        except Exception as e:
            print(f"禁用开机自启动失败: {e}")
    
    def quit_app(self, icon, item):
        """退出应用"""
        self.stop_server()
        icon.stop()
    
    def create_menu(self):
        """创建托盘菜单"""
        autostart_text = "✓ 开机启动" if self.is_autostart_enabled() else "开机启动"
        
        return pystray.Menu(
            pystray.MenuItem("打开PDF工具箱", self.open_browser, default=True),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(autostart_text, self.toggle_autostart),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("退出", self.quit_app)
        )
    
    def run(self):
        """运行托盘应用"""
        # 启动服务器
        self.start_server()
        
        # 创建托盘图标
        self.icon = pystray.Icon(
            "PDFToolbox",
            self.create_image(),
            "PDF工具箱",
            self.create_menu()
        )
        
        # 运行托盘应用
        self.icon.run()

if __name__ == '__main__':
    # 设置工作目录
    if getattr(sys, 'frozen', False):
        # 如果是打包后的exe
        application_path = os.path.dirname(sys.executable)
    else:
        # 如果是脚本运行
        application_path = os.path.dirname(os.path.abspath(__file__))
    
    os.chdir(application_path)
    
    # 创建必要的目录
    os.makedirs('static/uploads', exist_ok=True)
    os.makedirs('static/temp', exist_ok=True)
    
    # 运行托盘应用
    tray_app = PDFToolboxTray()
    tray_app.run()
