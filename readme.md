# Lab 3 & 4
## Abdallah Ehab


### create network_1:

![alt text](image.png)

### create network_2:
![alt text](image-1.png)


### create container maria_db and connect it to network2:
![alt text](image-2.png)

### create container flask_app_contaienr and connect it to network_1

![alt text](image-3.png)

### connect flask_app_container to network 2 :
![alt text](image-4.png)

### run the a container of nginx image and connect it to network_1:
![alt text](image-5.png)

### look up the ip of flask_app_container:

![alt text](image-6.png)

`the ip is 172.22.0.2`

### exec nginx container and curl the ip since nginx and flask app are connected to the same network :

![alt text](image-7.png)


## Docker compose part:


### maria db and nginx docker compose file
```
version: '3.8'

services:
  nginx:
    image: nginx:latest
    container_name: nginx_container
    networks:
      - network1
      - network2

  db:
    image: mysql:latest
    container_name: mariadb_container
    environment:
      MYSQL_ROOT_PASSWORD: pass
    networks:
      - network2
    volumes:
      - db_data:/var/lib/mysql

networks:
  network1:
    driver: bridge
  network2:
    driver: bridge

volumes:
  db_data:
```

### flash docker file :

```
FROM python:3.9-slim
WORKDIR /code
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
RUN pip install flask redis
COPY . .
CMD ["flask", "run"]
```

**explanation: we need to install flask and redis to build the image**


```
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8080:5000"
    volumes:
      - .:/code
    environment:
      FLASK_ENV: development
  redis:
    image: "redis:alpine"
```

**we can then configure how the containers will run different services, dependencies of each container,env variables etc...**

**so here flash our flask application needs the following configurations to run**