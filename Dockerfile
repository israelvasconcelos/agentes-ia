# Usa uma imagem leve do Python
FROM python:3.11-slim

# Define a pasta de trabalho dentro do container
WORKDIR /app

# Copia tudo da sua pasta atual para dentro do container
COPY . /app

# Instala as ferramentas necessárias listadas no requirements
RUN pip install --no-cache-dir -r requirements.txt

# Comando para rodar o seu robô
CMD ["python", "main.py"]