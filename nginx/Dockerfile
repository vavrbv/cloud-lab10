# Следует указывать версию базового образа для воспроизводимости.
FROM nginx:1.27-alpine

WORKDIR /etc/nginx

RUN rm ./conf.d/default.conf

COPY ./ssl/www.example.com.crt ./
COPY ./ssl/www.example.com.key ./

# Актуальные docker-образы nginx поддерживают шаблоны конфигурации,
# их удобно использовать для изменения параметров без пересборки образа.
COPY default.conf.template ./templates/default.conf.template
