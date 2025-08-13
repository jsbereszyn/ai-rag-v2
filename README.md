1. 安装所需环境: pip install -r requirements.txt

2. 设置openai 的api_key 环境变量: set OPENAI_API_KEY=省略

3. 启动web server: python app.py

4. 客户端使用 postman 请求
post http://localhost:8080/rag
body json
```
{
    "question": "英格兰联赛比分多少及谁进球几个了，用中文回答"
}
```