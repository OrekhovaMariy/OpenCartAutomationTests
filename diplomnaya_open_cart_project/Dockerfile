FROM python
LABEL authors="maryaorekhova"
WORKDIR /pythonProject/diplomnaya_open_cart_project
COPY requirements.txt ./diplomnaya_open_cart_project/
RUN pip install -r ./diplomnaya_open_cart_project/requirements.txt
COPY . .
ENTRYPOINT ["pytest"]
