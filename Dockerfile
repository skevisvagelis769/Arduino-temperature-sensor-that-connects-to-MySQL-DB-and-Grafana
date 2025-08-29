FROM ubuntu:latest

RUN apt update 
RUN apt install  -y python3 python3-pip
RUN apt install  -y python3.12-venv
RUN python3 -m venv /usr/app/src/bin
RUN apt install -y pipx
RUN pip3 install pyserial --break-system-packages
RUN pip3 install mysql-connector-python --break-system-packages

WORKDIR /usr/app/src

COPY serialRead.py ./

CMD ["python3","./serialRead.py"]