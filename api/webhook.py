import json, os, sys
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bot

SECRET = os.environ.get("WEBHOOK_SECRET", "")

class handler(BaseHTTPRequestHandler):
    def reply(self, code, text):
        self.send_response(code)
        self.end_headers()
        self.wfile.write(text.encode())

    def do_GET(self):
        self.reply(200, "Bot webhook is live")

    def do_POST(self):
        if not SECRET or self.headers.get("X-Telegram-Bot-Api-Secret-Token") != SECRET:
            return self.reply(401, "no")
        update = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
        if not bot.username:
            bot.username = bot.tg("getMe")["username"]
        bot.handle(update)
        self.reply(200, "ok")
