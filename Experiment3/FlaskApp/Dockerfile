# 使用官方 Python 镜像
FROM python:3.11.4

# 设置工作目录
WORKDIR /app

# 将当前目录下的文件复制到容器中的 /app 目录
COPY . /app


# 安装所需的依赖包
RUN pip install --index-url https://pypi.tuna.tsinghua.edu.cn/simple  --no-cache-dir -r requirements.txt


# 暴露容器的端口号
EXPOSE 5000


# 设置容器启动时运行的命令
CMD ["python", "/app/FlaskApp/__init__.py", "--host", "0.0.0.0", "--port", "5000"]