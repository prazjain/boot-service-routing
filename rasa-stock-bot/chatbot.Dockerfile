# Extend the official Rasa Image
FROM rasa/rasa:2.5.1-full
# Use subdirectory as working directory
WORKDIR /app
USER root
COPY ./ /app
#USER 1001
CMD [ "run","-m","/app/models","--enable-api","--cors","*" , "--debug"]
