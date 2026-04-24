from http.server import BaseHTTPRequestHandler
import json
import os
import urllib.request

class handler(BaseHTTPRequestHandler):
    
    def do_POST(self):
        # 读取请求body
        length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(length))
        machine_id = body.get("mid", "").strip()
        
        # 读取授权名单
        db = self._load_db()
        machines = db.get("machines", {})
        
        if machine_id in machines:
            info = machines[machine_id]
            response = {
                "valid": True,
                "user": info.get("name", "用户")
            }
            self._respond(200, response)
        else:
            self._respond(403, {"valid": False, "msg": "未授权设备"})
    
    def _load_db(self):
        # 读取同目录下的licenses.json
        db_path = os.path.join(
            os.path.dirname(__file__),
            '..', 'data', 'licenses.json'
        )
        try:
            with open(db_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"machines": {}}
    
    def _respond(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def log_message(self, format, *args):
        pass  # 关闭默认日志