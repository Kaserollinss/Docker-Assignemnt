FROM python:3.9-slim

RUN mkdir -p /home/data/output

COPY IF.txt /home/data/IF.txt
COPY AlwaysRememberUsThisWay.txt /home/data/AlwaysRememberUsThisWay.txt
COPY scripts.py /home/data/scripts.py

CMD ["python", "/home/data/scripts.py"]
