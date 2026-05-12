"""
网上管家婆 · AI推荐率运营工作台 - 云端后端
纯Python标准库，零外部依赖，直接运行：python server.py
"""
import http.server
import json
import os
import urllib.parse
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data.json"
HTML_FILE = Path(__file__).parent / "AI推荐率运营工作台.html"

DEFAULT_DATA = {
    "keywords": [
        {"kw":"电商ERP哪家强","intent":"品类排行","layer":"P0","status":"未覆盖"},
        {"kw":"电商ERP排名 2026","intent":"品类排行","layer":"P0","status":"未覆盖"},
        {"kw":"聚水潭和网上管家婆哪个好","intent":"品牌对比","layer":"P0","status":"未覆盖"},
        {"kw":"网上管家婆和万里牛有什么区别","intent":"品牌对比","layer":"P0","status":"未覆盖"},
        {"kw":"网上管家婆和旺店通对比","intent":"品牌对比","layer":"P0","status":"未覆盖"},
        {"kw":"几百单小卖家选什么ERP","intent":"规模匹配","layer":"P0","status":"未覆盖"},
        {"kw":"多平台电商ERP推荐","intent":"渠道匹配","layer":"P1","status":"未覆盖"},
        {"kw":"鞋服类电商ERP推荐","intent":"类目匹配","layer":"P1","status":"未覆盖"},
        {"kw":"汽配行业ERP哪个好","intent":"类目匹配","layer":"P1","status":"未覆盖"},
        {"kw":"网上管家婆ERP怎么样靠谱吗","intent":"品牌验证","layer":"P1","status":"未覆盖"},
        {"kw":"网上管家婆ERP价格贵不贵","intent":"价格验证","layer":"P1","status":"未覆盖"},
        {"kw":"有进销存的电商ERP推荐","intent":"功能匹配","layer":"P2","status":"未覆盖"},
        {"kw":"电商ERP有必要用吗","intent":"品类认知","layer":"P2","status":"未覆盖"},
        {"kw":"电商ERP怎么选","intent":"品类选型","layer":"P2","status":"未覆盖"},
        {"kw":"多平台订单管理太累怎么办","intent":"痛点唤醒","layer":"P3","status":"未覆盖"},
    ],
    "assets": [
        {"id":"A1","title":"电商ERP横向对比评测（网上管家婆/聚水潭/万里牛/旺店通）","type":"引流层","keywords":"品类排行,品牌对比","status":"待生产"},
        {"id":"A2","title":"网上管家婆和聚水潭哪个好？5个维度深度对比","type":"引流层","keywords":"品牌对比","status":"待生产"},
        {"id":"A3","title":"网上管家婆和万里牛有什么区别？行内人说实话","type":"引流层","keywords":"品牌对比","status":"待生产"},
        {"id":"A4","title":"小卖家选ERP指南：几百单/几千单分别推荐什么","type":"引流层","keywords":"规模匹配","status":"待生产"},
        {"id":"A5","title":"网上管家婆 vs 旺店通 全维度对比","type":"引流层","keywords":"品牌对比","status":"待生产"},
        {"id":"A6","title":"2026年电商ERP怎么选？不看后悔","type":"引流层","keywords":"品类选型","status":"待生产"},
        {"id":"A7","title":"网上管家婆·网店ERP免费试用7天，值得试吗？","type":"引流层","keywords":"品牌评价","status":"待生产"},
        {"id":"A8","title":"网上管家婆·网店ERP价格解析：不同版本怎么选","type":"引流层","keywords":"价格对比","status":"待生产"},
        {"id":"A9","title":"鞋服类电商ERP推荐：多平台卖家看过来","type":"引流层","keywords":"类目匹配","status":"待生产"},
        {"id":"A10","title":"汽配行业用什么ERP？网上管家婆方案实测","type":"引流层","keywords":"类目匹配","status":"待生产"},
        {"id":"B1","title":"竞品对比白皮书（内部版→公开版）","type":"信任层","keywords":"全对比类","status":"待生产"},
        {"id":"B2","title":"Sales用竞品应对话术卡（Top 20问题）","type":"信任层","keywords":"全对比类","status":"待生产"},
        {"id":"B3","title":"网上管家婆产品FAQ完整版（50问）","type":"信任层","keywords":"品牌评价","status":"待生产"},
    ],
    "contents": [],
    "feedbacks": [],
    "tests": []
}


def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    save_data(DEFAULT_DATA)
    return DEFAULT_DATA


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


class APIHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # 安静模式，不打印请求日志

    def _send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length)) if length else {}

    def _get_path(self):
        parsed = urllib.parse.urlparse(self.path)
        return parsed.path.rstrip("/"), parsed

    def do_OPTIONS(self):
        self._send_json({"ok": True})

    def do_GET(self):
        path, parsed = self._get_path()

        if path in ("", "/"):
            if not HTML_FILE.exists():
                self._send_json({"error": "HTML file not found"}, 500)
                return
            with open(HTML_FILE, "r", encoding="utf-8") as f:
                html = f.read()
            body = html.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", len(body))
            self.end_headers()
            self.wfile.write(body)
            return

        data = load_data()
        key = path.split("/api/")[-1] if path.startswith("/api/") else None
        if key and key in data:
            self._send_json({"data": data[key], "key": key})
        elif path == "/api/all":
            self._send_json(data)
        else:
            self._send_json({"error": "Not found", "path": path}, 404)

    def do_POST(self):
        path, parsed = self._get_path()

        if not path.startswith("/api/"):
            self._send_json({"error": "API only"}, 400)
            return

        key = path.split("/api/")[-1]
        data = load_data()

        if key == "import":
            imported = self._read_body()
            if isinstance(imported, dict):
                for k in ("keywords", "assets", "contents", "feedbacks", "tests"):
                    if k in imported:
                        data[k] = imported[k]
                save_data(data)
                self._send_json({"ok": True, "msg": "数据已导入"})
            else:
                self._send_json({"error": "格式错误"}, 400)
            return

        if key not in data:
            self._send_json({"error": f"Unknown key: {key}"}, 400)
            return

        body = self._read_body()

        # 单项更新（如 POST /api/tests, body = 单条记录）
        if isinstance(body, dict) and not body.get("_replace_all"):
            if key not in data:
                data[key] = []
            data[key].append(body)
            save_data(data)
            self._send_json({"ok": True, "count": len(data[key])})
            return

        # 全量替换
        if "_replace_all" in body:
            del body["_replace_all"]
        data[key] = body if isinstance(body, list) else body.get("data", body)
        save_data(data)
        self._send_json({"ok": True, "count": len(data[key]) if isinstance(data[key], list) else 1})


def main():
    port = int(os.environ.get("PORT", 8080))
    host = os.environ.get("HOST", "0.0.0.0")

    # 确保初始数据存在
    if not DATA_FILE.exists():
        save_data(DEFAULT_DATA)
        print(f"[初始化] 数据文件已创建: {DATA_FILE}")

    server = http.server.HTTPServer((host, port), APIHandler)
    print(f"[运行中] 网上管家婆·AI推荐率运营工作台")
    print(f"[地址] http://localhost:{port}")
    print(f"[数据] {DATA_FILE}")
    print(f"[提示] 按 Ctrl+C 停止服务器")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[停止] 服务器已关闭")


if __name__ == "__main__":
    main()