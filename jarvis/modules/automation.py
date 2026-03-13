import os
import webbrowser
import platform
import subprocess

class Automation:
    def open_website(self, url):
        """Opens a website in the default browser."""
        if not url.startswith('http'):
            url = 'https://' + url
        webbrowser.open(url)
        return f"Opening {url}"

    def open_app(self, app_name):
        """Attempts to open an application."""
        os_name = platform.system()
        
        try:
            if os_name == 'Windows':
                # Common apps
                if 'notepad' in app_name:
                    subprocess.Popen(['notepad.exe'])
                elif 'calculator' in app_name:
                    subprocess.Popen(['calc.exe'])
                elif 'chrome' in app_name:
                    subprocess.Popen(['start', 'chrome'], shell=True)
                else:
                    # General start command
                    subprocess.Popen(['start', app_name], shell=True)
                return f"Opening {app_name}"
            else:
                return "I only support application opening on Windows for now."
        except Exception as e:
            return f"Failed to open {app_name}: {e}"

    def execute_command(self, command):
        """Parses and executes a command string."""
        command = command.lower()
        
        if "open" in command:
            target = command.replace("open", "").strip()
            if any(ext in target for ext in ['.com', '.org', '.net', 'google', 'youtube']):
                 return self.open_website(target)
            else:
                 return self.open_app(target)
        
        return None
