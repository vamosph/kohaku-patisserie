"""本機開發入口：執行 `python app.py` 即可預覽網站。"""

from api.index import app

if __name__ == "__main__":
    app.run(debug=True, port=5000)
