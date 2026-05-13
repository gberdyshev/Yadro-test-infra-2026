FROM ubuntu:22.04@sha256:962f6cadeae0ea6284001009daa4cc9a8c37e75d1f5191cf0eb83fe565b63dd7

WORKDIR /app

RUN apt-get update && apt-get install -y python3 python3-pip

COPY main.py req.txt ./

RUN pip3 install --no-cache-dir -r req.txt

CMD ["python3", "./main.py"]
